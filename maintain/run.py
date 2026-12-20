#!/usr/bin/env python3
"""One maintain run: intake, one agent, prove, hand over. Or a refusal, or a note.

    python3 maintain/run.py --source gh:RUN_ID --gh-repo OWNER/NAME --remote URL \\
        --pr-mode gh --patterns FILE
    python3 maintain/run.py --source local:A..B --remote /path/remote.git \\
        --pr-mode file --patterns FILE --state DIR        (trials)

Limits enforced here, outside the agent:
  - one attempt per failure: the ledger in the state folder, keyed by the failed run
  - spending: the agent gets --max-budget-usd PER_RUN; a run does not start when today's
    spending plus PER_RUN would pass DAILY
  - one run at a time (a lock), and a timeout after which the agent is killed
  - the agent works in a fresh clone with no remote, no global git configuration and no
    gh login; only handover.py pushes, after prove.py and its own refusals
See README.md. Exit 0: a draft was handed over; 1: stopped with a note; 2: refused
before starting; 3: the agent could not log in.
"""

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import handover as handover_step  # noqa: E402
import intake as intake_step  # noqa: E402
import prove as prove_step  # noqa: E402

AGENT_ENV = ["HOME", "USER", "LANG", "TERM", "PATH", "CLAUDE_CONFIG_DIR",
             "CLAUDE_CODE_OAUTH_TOKEN"]
# A second layer only: the guarantees are the clone with no remote, the scrubbed
# environment and handover.py. Seen to hold under skipped permissions for a direct
# `gh` call; a command wrapped in another (bash -c ...) may get past these patterns.
DENY = {"permissions": {"deny": [
    "Bash(git push:*)", "Bash(gh:*)", "Bash(curl:*)", "Bash(wget:*)",
    "Read(~/.ssh/**)", "Read(~/.config/gh/**)", "Read(~/.git-credentials)",
    "Read(~/.config/workflow-maintain/**)"]}}
AUTH_WORDS = re.compile(r"log ?in|authenticat|oauth|invalid api key|401|token|credential|"
                        r"cannot be renewed|not logged", re.I)


def agent_command(prompt, model, per_run):
    return ["claude", "-p", prompt, "--model", model, "--output-format", "stream-json",
            "--verbose", "--dangerously-skip-permissions", "--setting-sources", "project,local",
            "--strict-mcp-config", "--settings", json.dumps(DENY),
            "--max-budget-usd", "%.2f" % per_run]


def run_agent(command, cwd, env, run_dir, timeout):
    transcript = os.path.join(run_dir, "transcript.jsonl")
    start = time.time()
    with open(transcript, "w") as out, open(os.path.join(run_dir, "stderr.txt"), "w") as err:
        proc = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=err,
                                stdin=subprocess.DEVNULL, start_new_session=True)
        try:
            code = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
            code = "timeout"
    result = {}
    for line in open(transcript, encoding="utf-8", errors="replace"):
        try:
            message = json.loads(line)
        except ValueError:
            continue
        if isinstance(message, dict) and message.get("type") == "result":
            result = message
    return {"exit": code, "seconds": round(time.time() - start),
            "cost_usd": result.get("total_cost_usd"), "turns": result.get("num_turns"),
            "subtype": result.get("subtype"), "is_error": result.get("is_error"),
            "text": result.get("result") or "",
            "stderr": open(os.path.join(run_dir, "stderr.txt"), errors="replace").read()}


def auth_failed(info):
    if info["is_error"] is False:
        return False
    text = info["text"] + "\n" + info["stderr"]
    barely_started = (info["turns"] or 0) <= 1 or not info["cost_usd"]
    return barely_started and bool(AUTH_WORDS.search(text))


def caller_identity():
    name = subprocess.run(["git", "config", "user.name"], capture_output=True, text=True).stdout.strip()
    email = subprocess.run(["git", "config", "user.email"], capture_output=True, text=True).stdout.strip()
    return name or "maintain loop", email or "maintain@localhost"


def new_run_dir(state, key):
    base = os.path.join(state, "runs", "%s-%s" % (common.today(), key))
    path, n = base, 1
    while os.path.exists(path):
        n += 1
        path = "%s-%d" % (base, n)
    os.makedirs(path)
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--source", required=True, help="gh:RUN_ID or local:A..B")
    parser.add_argument("--remote", required=True, help="where to clone the project from")
    parser.add_argument("--push-url", help="where handover pushes; --remote by default")
    parser.add_argument("--gh-repo", help="OWNER/NAME, for gh: sources and --pr-mode gh")
    parser.add_argument("--pr-mode", choices=["file", "gh"], default="file")
    parser.add_argument("--patterns", help="personal patterns file; without it nothing is pushed")
    parser.add_argument("--state", default=common.default_state())
    parser.add_argument("--per-run-usd", type=float, default=2.0)
    parser.add_argument("--daily-usd", type=float, default=4.0)
    parser.add_argument("--model", default="claude-opus-5-5")
    parser.add_argument("--timeout", type=int, default=1800, help="seconds for the agent")
    parser.add_argument("--max-lines", type=int, default=40)
    args = parser.parse_args()

    state = os.path.abspath(args.state)
    os.makedirs(state, exist_ok=True)
    why = common.outside_any_project(state)
    if why:
        sys.exit("The state folder must be outside any project: %s." % why)
    patterns = os.path.abspath(args.patterns) if args.patterns else None

    with common.Lock(state):
        ledger = common.Ledger(state)
        key = intake_step.key_of(args.source)
        try:
            intake_step.check_limits(ledger, key, args.per_run_usd, args.daily_usd)
        except intake_step.Refused as refused:
            print("refused: %s" % refused)
            return 2

        run_dir = new_run_dir(state, key)
        work = os.path.join(run_dir, "work")
        subprocess.run(["git", "clone", "-q", args.remote, work], check=True, env=common.git_env())
        try:
            found = intake_step.intake(args.source, work, run_dir, args.gh_repo, patterns=patterns)
        except intake_step.Refused as refused:
            print("refused: %s" % refused)
            open(os.path.join(run_dir, "summary.md"), "w").write("Refused at intake: %s\n" % refused)
            return 2

        # The attempt counts from here, at the full per-run limit until the cost is known.
        ledger.write(key=key, date=common.today(), outcome="running",
                     cost_usd=args.per_run_usd, run_dir=run_dir)
        base = found["commit"]
        branch = "maintain/%s" % key
        common.git(work, "checkout", "-q", "-B", "main", base)
        common.git(work, "remote", "remove", "origin")
        name, email = caller_identity()
        common.git(work, "config", "user.name", name)
        common.git(work, "config", "user.email", email)

        check = "python3 scripts/check.py --at %s%s" % (
            "main", " --commits %s..main" % found["last_green"][:12] if found["last_green"] else "")
        prompt = open(common.PROMPT_FILE, encoding="utf-8").read().format(
            record=run_dir, commit=base, since=found["last_green"] or "unknown",
            failed=", ".join(found["failed"]) or "see the record", check=check, branch=branch,
            protected=", ".join(handover_step.load_protected()))
        empty_gh = os.path.join(run_dir, "no-gh-login")
        os.makedirs(empty_gh, exist_ok=True)
        env = {k: os.environ[k] for k in AGENT_ENV if k in os.environ}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GH_CONFIG_DIR=empty_gh)
        if patterns:
            env["REPO_CHECK_PERSONAL"] = patterns
        info = run_agent(agent_command(prompt, args.model, args.per_run_usd), work, env,
                         run_dir, args.timeout)

        if auth_failed(info):
            ledger.write(key=key, date=common.today(), outcome="auth-failed",
                         cost_usd=info["cost_usd"] or 0, run_dir=run_dir)
            message = ("The agent could not log in, so nothing was done: %s. Renew the token "
                       "(see maintain/README.md) and run again; this failure stays open."
                       % (info["text"] or info["stderr"]).strip()[:300])
            open(os.path.join(run_dir, "summary.md"), "w").write(message + "\n")
            print(message)
            return 3

        outcome_file = os.path.join(run_dir, "outcome.txt")
        said = open(outcome_file).read().strip().lower() if os.path.exists(outcome_file) else ""
        has_branch = bool(common.git(work, "rev-parse", "--verify", "-q", branch, check=False))
        dirty = common.git(work, "status", "--porcelain", check=False)
        steps, result, code = [], None, 1
        if info["subtype"] and info["subtype"] != "success":
            steps.append("The agent ended with %s." % info["subtype"])
        if info["exit"] == "timeout":
            steps.append("The agent was killed after %ss." % args.timeout)
        if said == "fix" and has_branch:
            problems, _, _ = prove_step.prove(work, base, branch, found["last_green"],
                                              patterns, out=run_dir)
            if problems:
                result = "stopped: not proved (%s)" % "; ".join(problems)
            else:
                steps.append("Proved: fails on main, passes on %s." % branch)
                refusals, done = handover_step.handover(
                    work, base, branch, run_dir, patterns, args.push_url or args.remote,
                    args.pr_mode, args.gh_repo, args.max_lines)
                if refusals:
                    result = "stopped: hand-over refused (%s)" % "; ".join(refusals)
                else:
                    result, code = "handed over: %s" % done, 0
        elif said == "stop":
            result = "stopped by the agent with a note"
        else:
            result = "stopped: the agent left no outcome%s" % (
                " but a branch %s, which was not pushed" % branch if has_branch else "")

        cost = info["cost_usd"] if info["cost_usd"] is not None else args.per_run_usd
        ledger.write(key=key, date=common.today(), outcome=result.split(":")[0],
                     cost_usd=cost, run_dir=run_dir)
        summary = "\n".join([
            "# Maintain run %s" % key, "",
            "- **Result:** %s" % result,
            "- **Agent:** exit %s after %ss, %s turns, cost %s USD (limit %.2f), %s" % (
                info["exit"], info["seconds"], info["turns"],
                "%.2f" % info["cost_usd"] if info["cost_usd"] is not None else "unknown",
                args.per_run_usd, info["subtype"]),
            "- **Spent today, this state folder:** %.2f USD of %.2f" % (
                ledger.spent_on(common.today()), args.daily_usd),
            "- **Agent said:** %s; branch %s %s" % (said or "nothing", branch,
                                                     "exists" if has_branch else "absent"),
            "- **Uncommitted in the clone:** %s" % (dirty.replace("\n", "; ") or "nothing"),
        ] + ["- %s" % s for s in steps] + ["", "Record: record.md. Note: note.md. "
                                             "Transcript: transcript.jsonl.", ""])
        open(os.path.join(run_dir, "summary.md"), "w").write(summary)
        with open(os.path.join(state, "latest.md"), "a") as latest:
            latest.write("%s  %s  %s\n" % (common.now(), key, result))
        print(summary)
        print("run folder: %s" % run_dir)
        return code


if __name__ == "__main__":
    sys.exit(main())
