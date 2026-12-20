#!/usr/bin/env python3
"""One maintain run: intake, one agent in a sandbox, prove, hand over. Or a refusal.

    python3 maintain/run.py --source gh:RUN_ID --gh-repo OWNER/NAME --remote URL \\
        --pr-mode gh --patterns FILE
    python3 maintain/run.py --source local:A..B --remote /path/remote.git \\
        --pr-mode file --patterns FILE --state DIR        (trials)

What the setup enforces, outside the agent (README.md says what it does not):
  - the agent and the project's check run in bwrap: read-only system, empty HOME, /run and
    /tmp, own process namespace; they see only the agent's clone, its output folder, a
    throwaway configuration folder, the patterns, the record and the agent's login
  - no git command runs in the agent's clone after it starts: its branch comes back as a
    bundle made in the sandbox, into a clone this script makes, where it is judged
  - one attempt per failure (the ledger), and no run while a maintain/ branch is open
  - spending: --max-budget-usd PER_RUN for the agent, DAILY in the ledger
  - one run at a time, a timeout, and the agent's processes killed when it ends
Exit: 0 a draft was handed over; 1 stopped with a note; 2 refused before starting;
3 the agent could not log in; 4 a passing error (usage limit, server error), try later;
5 the agent crashed, or the sandbox cannot run.
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import handover as handover_step  # noqa: E402
import intake as intake_step  # noqa: E402

# A second layer only, inside the sandbox.
DENY = {"permissions": {"deny": ["Bash(git push:*)", "Bash(gh:*)", "Bash(curl:*)", "Bash(wget:*)"]}}
AUTH = re.compile(r"not logged in|please run /login|invalid bearer token|authentication_error|"
                  r"oauth token has expired|cannot be renewed|invalid api key", re.I)
TRANSIENT = re.compile(r"usage limit|rate limit|hit your limit|overloaded|api error: 5\d\d|"
                       r"internal server error|service unavailable|\b529\b", re.I)


def end(proc):
    """The agent's whole process group, whatever state it is in."""
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def kill_inside(folder):
    """Any process left with its working folder inside the run, such as one that left the
    process group. Never a process outside it."""
    folder = os.path.realpath(folder)
    for pid in filter(str.isdigit, os.listdir("/proc")):
        try:
            cwd = os.path.realpath("/proc/%s/cwd" % pid)
        except OSError:
            continue
        if (cwd == folder or cwd.startswith(folder + "/")) and int(pid) != os.getpid():
            try:
                os.kill(int(pid), signal.SIGKILL)
            except OSError:
                pass


def run_agent(command, env, cwd, run_dir, timeout):
    transcript = os.path.join(run_dir, "transcript.jsonl")
    start = time.time()
    with open(transcript, "w") as out, open(os.path.join(run_dir, "stderr.txt"), "w") as err:
        proc = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=err,
                                stdin=subprocess.DEVNULL, start_new_session=True)
        try:
            code = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            code = "timeout"
        finally:
            end(proc)
            proc.wait()
            kill_inside(run_dir)
    result = None
    for line in open(transcript, encoding="utf-8", errors="replace"):
        try:
            message = json.loads(line)
        except ValueError:
            continue
        if isinstance(message, dict) and message.get("type") == "result":
            result = message
    return {"exit": code, "seconds": round(time.time() - start), "result": result is not None,
            "cost_usd": (result or {}).get("total_cost_usd"), "turns": (result or {}).get("num_turns"),
            "subtype": (result or {}).get("subtype"), "is_error": (result or {}).get("is_error"),
            "text": (result or {}).get("result") or "",
            "stderr": open(os.path.join(run_dir, "stderr.txt"), errors="replace").read()[-2000:]}


def classify(info, stand_in):
    if stand_in:
        return None if info["exit"] == 0 else "crashed"
    text = info["text"] + "\n" + info["stderr"]
    if info["is_error"] and AUTH.search(text):
        return "auth-failed"
    if info["is_error"] and info["subtype"] != "error_max_budget_usd" and TRANSIENT.search(text):
        return "transient"
    if not info["result"] and info["exit"] != "timeout":
        return "crashed"
    return None


def caller_identity():
    def get(key):
        return subprocess.run(["git", "config", key], capture_output=True, text=True).stdout.strip()
    return get("user.name") or "maintain loop", get("user.email") or "maintain@localhost"


def main():
    os.umask(0o077)
    for number in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(number, lambda n, _: sys.exit(128 + n))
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
    parser.add_argument("--stand-in", help="trials only: a script run instead of the agent")
    args = parser.parse_args()

    allowed = handover_step.load_allowed()  # before the agent exists
    secrets = common.known_secrets()
    stand_in = os.path.abspath(args.stand_in) if args.stand_in else None
    if stand_in and args.pr_mode != "file":
        sys.exit("--stand-in is for trials, with --pr-mode file.")
    no_sandbox = common.sandbox_works()
    if no_sandbox and not stand_in:
        print("refused: the sandbox cannot run here (%s), and nothing runs without it. "
              "See maintain/README.md, 'The sandbox'." % no_sandbox)
        return 5
    state = os.path.abspath(args.state)
    os.makedirs(state, exist_ok=True)
    why = common.outside_any_project(state)
    if why:
        sys.exit("The state folder must be outside any project: %s." % why)
    patterns = os.path.abspath(args.patterns) if args.patterns else None
    push_url = args.push_url or args.remote

    with common.Lock(state):
        ledger = common.Ledger(state)
        run_dir = os.path.join(state, "runs", time.strftime("%Y-%m-%d-%H%M%S"))
        os.makedirs(run_dir)
        theirs = os.path.join(run_dir, "agent")      # the agent's clone
        out = os.path.join(run_dir, "out")           # what the agent may write
        config = os.path.join(run_dir, "agent-config")
        for folder in (out, config):
            os.makedirs(folder)
        ours = os.path.join(run_dir, "intake")
        common.clone(args.remote, ours)
        try:
            found = intake_step.intake(args.source, ours, run_dir, args.gh_repo,
                                       patterns=patterns, allow_host=bool(stand_in))
            key = found["key"]
            intake_step.check_limits(ledger, key, args.per_run_usd, args.daily_usd)
            open_branches = subprocess.run(
                ["git", "ls-remote", "--heads", push_url, "refs/heads/maintain/*"],
                capture_output=True, text=True, timeout=common.TIMEOUT,
                env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")}).stdout.split()
            if open_branches:
                raise intake_step.Refused(
                    "a maintain branch is still open (%s): one at a time. Delete it once its "
                    "draft is merged or closed." % open_branches[1])
        except intake_step.Refused as refused:
            print("refused: %s" % refused)
            open(os.path.join(run_dir, "summary.md"), "w").write("Refused: %s\n" % refused)
            return 2
        common.remove(ours)

        previous = ledger.entries().get(key) or {}
        tries = previous.get("tries", 0) + 1 if previous.get("outcome") in intake_step.RETRYABLE else 1
        ledger.write(key=key, date=common.today(), outcome="running", tries=tries,
                     cost_usd=args.per_run_usd, run_dir=run_dir)
        base, since = found["commit"], found["last_green"]
        branch = "maintain/%s" % key
        common.clone(args.remote, theirs)
        common.git(theirs, "checkout", "-q", "-B", "main", base)
        common.git(theirs, "remote", "remove", "origin")
        name, email = caller_identity()
        common.git(theirs, "config", "user.name", name)
        common.git(theirs, "config", "user.email", email)

        check = "python3 scripts/check.py --at main%s" % (
            " --commits %s..main" % since[:12] if since else "")
        prompt = open(common.PROMPT_FILE, encoding="utf-8").read().format(
            record=os.path.join(run_dir, "record.md"), out=out, commit=base,
            since=since or "unknown", failed=", ".join(found["failed"]) or "see the record",
            check=check, branch=branch, allowed=", ".join(allowed))
        env = {"CLAUDE_CONFIG_DIR": config}
        ro = [os.path.join(run_dir, "record.md")] + ([patterns] if patterns else [])
        if patterns:
            env["REPO_CHECK_PERSONAL"] = patterns
        if stand_in:
            command = ["bash", stand_in]
            env.update(OUT=out, BRANCH=branch, MODE=os.environ.get("STAND_IN_MODE", ""),
                       FAKE_TOKEN=os.environ.get("CLAUDE_CODE_OAUTH_TOKEN", ""))
            ro.append(stand_in)
        else:
            cli = os.path.realpath(shutil.which("claude") or "claude")
            bin_dir = os.path.join(run_dir, "bin")
            os.makedirs(bin_dir)
            os.symlink(cli, os.path.join(bin_dir, "claude"))
            ro += [cli, bin_dir]
            env["PATH"] = "%s:/usr/local/bin:/usr/bin:/bin" % bin_dir
            if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
                env["CLAUDE_CODE_OAUTH_TOKEN"] = os.environ["CLAUDE_CODE_OAUTH_TOKEN"]
            elif common.login_file():
                # The login the tool already has, visible read-only at the one path it reads.
                placeholder = os.path.join(config, ".credentials.json")
                open(placeholder, "w").close()
                ro.append(placeholder)
            command = ["claude", "-p", prompt, "--model", args.model,
                       "--output-format", "stream-json", "--verbose",
                       "--dangerously-skip-permissions", "--setting-sources", "user",
                       "--strict-mcp-config", "--settings", json.dumps(DENY),
                       "--max-budget-usd", "%.2f" % args.per_run_usd]
        rw = [theirs, out, config]
        if no_sandbox:
            command, run_env = common.host_fallback(command, env)
        else:
            run_env = None
            command = common.sandboxed(command, rw=rw, ro=ro, env=env, cwd=theirs)
            if not stand_in and not os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") and common.login_file():
                # bind the real login file over the placeholder, read-only
                i = command.index("--unshare-pid")
                command[i:i] = ["--ro-bind", common.login_file(),
                                os.path.join(config, ".credentials.json")]
        info = run_agent(command, run_env, theirs, run_dir, args.timeout)

        kind = classify(info, stand_in)
        cost = info["cost_usd"] if info["cost_usd"] is not None else (
            0 if stand_in or kind in ("auth-failed", "transient") else args.per_run_usd)
        if kind in ("auth-failed", "transient", "crashed"):
            ledger.write(key=key, date=common.today(), outcome=kind, tries=tries,
                         cost_usd=cost, run_dir=run_dir)
            message = {"auth-failed": "The agent could not log in, so nothing was done",
                       "transient": "A passing error stopped the agent (try %d of %d)"
                                    % (tries, intake_step.MAX_TRIES),
                       "crashed": "The agent ended without a result"}[kind]
            message += ": %s" % (info["text"] or info["stderr"]).strip()[-300:]
            open(os.path.join(run_dir, "summary.md"), "w").write(message + "\n")
            print(message)
            return {"auth-failed": 3, "transient": 4, "crashed": 5}[kind]

        said = common.safe_read(os.path.join(out, "outcome.txt")).strip().lower()
        steps, code = [], 1
        if info["subtype"] and info["subtype"] != "success":
            steps.append("The agent ended with %s." % info["subtype"])
        if info["exit"] == "timeout":
            steps.append("The agent was killed after %ss." % args.timeout)
        if said == "fix":
            # The branch comes back as a bundle made inside the sandbox; from here on, no
            # git command runs in the agent's clone.
            export = os.path.join(run_dir, "export")
            os.makedirs(export)
            bundle = os.path.join(export, "branch.bundle")
            make = ["git", "-C", theirs, "bundle", "create", bundle,
                    "refs/heads/%s" % branch, "^%s" % base]
            if no_sandbox:
                make, make_env = common.host_fallback(make)
            else:
                make, make_env = common.sandboxed(make, rw=[export], ro=[theirs], cwd=export), None
            subprocess.run(make, env=make_env, capture_output=True, timeout=common.TIMEOUT)
            final = os.path.join(run_dir, "judge")
            common.clone(args.remote, final)
            fetched = subprocess.run(["git", "-C", final, "fetch", "-q", "--no-tags", bundle,
                                      "+refs/heads/%s:refs/heads/%s" % (branch, branch)],
                                     capture_output=True, text=True, env=common.git_env(),
                                     timeout=common.TIMEOUT)
            if fetched.returncode != 0:
                result = "stopped: the agent said fix, but no branch %s came back" % branch
            else:
                refusals, done = handover_step.handover(
                    final, base, since, branch, run_dir, out, patterns, allowed, secrets,
                    push_url, args.pr_mode, args.gh_repo, args.max_lines, bool(stand_in))
                if refusals:
                    result = "stopped: hand-over refused (%s)" % "; ".join(refusals)
                else:
                    result, code = "handed over: %s" % done, 0
        elif said == "stop":
            result = "stopped by the agent with a note"
        else:
            result = "stopped: the agent left no outcome"

        ledger.write(key=key, date=common.today(), outcome=result.split(":")[0], tries=tries,
                     cost_usd=cost, run_dir=run_dir)
        summary = "\n".join([
            "# Maintain run %s" % key, "",
            "- **Result:** %s" % result,
            "- **Agent:** %s, exit %s after %ss, %s turns, cost %s USD (limit %.2f), %s" % (
                "stand-in %s" % os.path.basename(stand_in) if stand_in else args.model,
                info["exit"], info["seconds"], info["turns"],
                "%.2f" % info["cost_usd"] if info["cost_usd"] is not None else "unknown",
                args.per_run_usd, info["subtype"]),
            "- **Sandbox:** %s" % ("NONE (%s): stand-in only" % no_sandbox if no_sandbox else "bwrap"),
            "- **Spent today, this state folder:** %.2f USD of %.2f" % (
                ledger.spent_on(common.today()), args.daily_usd),
            "- **Agent said:** %s" % (said or "nothing"),
        ] + ["- %s" % s for s in steps] + [
            "", "Record: record.md. Note: out/note.md. Transcript: transcript.jsonl.", ""])
        open(os.path.join(run_dir, "summary.md"), "w").write(summary)
        with open(os.path.join(state, "latest.md"), "a") as latest:
            latest.write("%s  %s  %s\n" % (common.now(), key, result))
        print(summary)
        print("run folder: %s" % run_dir)
        return code


if __name__ == "__main__":
    sys.exit(main())
