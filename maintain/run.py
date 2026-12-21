#!/usr/bin/env python3
"""One maintain run: intake, one agent in a container, prove, hand over. Or a refusal.

    python3 maintain/run.py --source gh:RUN_ID --gh-repo OWNER/NAME --remote URL \\
        --pr-mode gh --patterns FILE
    python3 maintain/run.py --source local:A..B --remote /path/remote.git \\
        --pr-mode file --patterns FILE --state DIR        (trials)

What the setup enforces, outside the agent (README.md says what it does not):
  - the agent and the project's check run in containers (common.sandboxed); the agent
    sees only its clone, its output folder, a throwaway configuration folder, the record
    and its login; the check has no network; the personal patterns never reach the agent
  - a failure of the private check ends in a note this script writes, with no agent
  - no git command runs in the agent's clone after it starts: its branch comes back as a
    bundle; only its final tree, rebuilt file by file, is pushed, as one commit this script makes
  - one attempt per failure (the ledger), and no run while a maintain/ branch is open
  - spending: --max-budget-usd PER_RUN for the agent, DAILY over every run in the ledger
  - one run at a time, a timeout, and the agent's container stopped when it ends
Exit: 0 a draft was handed over; 1 stopped with a note; 2 refused before starting;
3 the agent could not log in; 4 a passing error (usage limit, server error), try later;
5 a crash, or the containers cannot run.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
import handover as handover_step  # noqa: E402
import intake as intake_step  # noqa: E402

AUTH = re.compile(r"not logged in|please run /login|invalid bearer token|authentication_error|"
                  r"oauth token has expired|cannot be renewed|invalid api key", re.I)
TRANSIENT = re.compile(r"usage limit|rate limit|(hit|reached) your( [\w-]+){0,3} limit|limit reached|"
                       r"overloaded|api error: 5\d\d|internal server error|"
                       r"service unavailable|\b529\b", re.I)
BOT_NAME, BOT_EMAIL = handover_step.BOT["GIT_AUTHOR_NAME"], handover_step.BOT["GIT_AUTHOR_EMAIL"]
PRIVATE_NOTE = """The private check failed on main: text matching a personal pattern reached a
commit there. No agent was started. Removing it means rewriting published history, which
is destructive and the user's decision. The record has the check's output, which never
shows the pattern or the text it matched.
"""


def run_agent(command, name, run_dir, timeout):
    transcript = os.path.join(run_dir, "transcript.jsonl")
    start = time.time()
    with open(transcript, "w") as out, open(os.path.join(run_dir, "stderr.txt"), "w") as err:
        proc = subprocess.Popen(command, stdout=out, stderr=err, stdin=subprocess.DEVNULL)
        try:
            code = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            code = "timeout"
        finally:
            common.stop(name)  # the container, and every process in it
            proc.kill()
            proc.wait()
    result = {}
    for line in open(transcript, encoding="utf-8", errors="replace"):
        try:
            message = json.loads(line)
        except ValueError:
            continue
        if isinstance(message, dict) and message.get("type") == "result":
            result = message
    return {"exit": code, "seconds": round(time.time() - start), "result": bool(result),
            "cost_usd": result.get("total_cost_usd"), "turns": result.get("num_turns"),
            "subtype": result.get("subtype"), "is_error": result.get("is_error"),
            "text": str(result.get("result") or ""),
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


def open_branch(remote):
    """Refuses while a maintain/ branch is open on the remote, or when that cannot be told."""
    listed = subprocess.run(["git", "ls-remote", "--heads", remote, "refs/heads/maintain/*"],
                            capture_output=True, encoding="utf-8", errors="replace",
                            timeout=common.TIMEOUT,
                            env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
    if listed.returncode != 0:
        raise intake_step.Refused("cannot list the remote's branches: %s" % listed.stderr.strip())
    if listed.stdout.split():
        raise intake_step.Refused("a maintain branch is still open (%s): one at a time. Delete "
                                  "it once its draft is merged or closed." % listed.stdout.split()[1])


def fetch_bundle(final, bundle, branch):
    """The agent's branch into our clone, from a regular file only, objects checked."""
    try:
        if not stat.S_ISREG(os.lstat(bundle).st_mode):
            return False
        with open(bundle, "rb") as handle:  # not a "gitdir:" file or anything else git reads
            if handle.readline() not in (b"# v2 git bundle\n", b"# v3 git bundle\n"):
                return False
    except OSError:
        return False
    fetched = subprocess.run(["git", "-C", final, "-c", "fetch.fsckObjects=true", "fetch", "-q",
                              "--no-tags", bundle, "+refs/heads/%s:refs/heads/%s" % (branch, branch)],
                             capture_output=True, env=common.git_env({"GIT_NO_LAZY_FETCH": "1"}),
                             timeout=common.TIMEOUT)
    return fetched.returncode == 0


def main():
    os.umask(0o077)
    for number in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(number, lambda n, _: sys.exit(128 + n))
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--source", required=True, help="gh:RUN_ID or local:A..B")
    parser.add_argument("--remote", required=True, help="where to clone from and push to")
    parser.add_argument("--gh-repo", help="OWNER/NAME, for gh: sources and --pr-mode gh")
    parser.add_argument("--pr-mode", choices=["file", "gh"], default="file")
    parser.add_argument("--patterns", required=True, help="personal patterns file")
    parser.add_argument("--state", default=common.default_state())
    parser.add_argument("--per-run-usd", type=float, default=2.0)
    parser.add_argument("--daily-usd", type=float, default=4.0)
    parser.add_argument("--model", default="claude-opus-5-6")
    parser.add_argument("--timeout", type=int, default=1800, help="seconds for the agent")
    parser.add_argument("--max-lines", type=int, default=40)
    parser.add_argument("--stand-in", help="trials only: a script run instead of the agent")
    args = parser.parse_args()

    allowed = handover_step.load_allowed()  # before the agent exists
    secrets = common.known_secrets()
    stand_in = os.path.abspath(args.stand_in) if args.stand_in else None
    if stand_in and args.pr_mode != "file":
        sys.exit("--stand-in is for trials, with --pr-mode file.")
    patterns = os.path.abspath(args.patterns)
    if not os.path.isfile(patterns) or not handover_step.personal(patterns):
        print("refused: no usable personal pattern in %s; nothing started." % patterns)
        return 2
    no_sandbox = common.sandbox_works()
    if no_sandbox:
        print("refused: containers cannot run here (%s), and nothing runs without them. "
              "See maintain/README.md, 'The sandbox'." % no_sandbox)
        return 5
    state = os.path.abspath(args.state)
    common.STATE_LABEL = hashlib.sha1(state.encode()).hexdigest()[:10]
    os.makedirs(state, exist_ok=True)
    why = common.outside_any_project(state)
    if why:
        sys.exit("The state folder must be outside any project: %s." % why)

    with common.Lock(state):
        left = common.stop_leftovers()
        if left:
            print("stopped %d container(s) a crashed run left behind" % len(left))
        ledger = common.Ledger(state)
        run_dir = os.path.join(state, "runs", time.strftime("%Y-%m-%d-%H%M%S"))
        theirs = os.path.join(run_dir, "agent")      # the agent's clone
        out = os.path.join(run_dir, "out")           # what the agent may write
        config = os.path.join(run_dir, "agent-config")
        for folder in (out, config):
            os.makedirs(folder)
        ours = os.path.join(run_dir, "intake")
        common.clone(args.remote, ours)
        try:
            found = intake_step.intake(args.source, ours, run_dir, args.gh_repo, patterns=patterns)
            key = found["key"]
            intake_step.check_limits(ledger, key, args.per_run_usd, args.daily_usd)
            open_branch(args.remote)
        except intake_step.Refused as refused:
            print("refused: %s" % refused)
            open(os.path.join(run_dir, "summary.md"), "w").write("Refused: %s\n" % refused)
            return 2
        common.remove(ours)

        def finish(result, code, cost, info=None, said=""):
            ledger.write(key=key, date=common.today(), outcome=result.split(":")[0], tries=tries,
                         cost_usd=cost, run_dir=run_dir)
            lines = ["# Maintain run %s" % key, "", "- **Result:** %s" % result]
            if info:
                lines.append("- **Agent:** %s, exit %s after %ss, %s turns, cost %s USD (limit "
                             "%.2f), %s" % ("stand-in" if stand_in else args.model, info["exit"],
                                            info["seconds"], info["turns"],
                                            "%.2f" % info["cost_usd"] if info["cost_usd"] is not None else "unknown",
                                            args.per_run_usd, info["subtype"]))
            lines += ["- **Spent today, this state folder:** %.2f USD of %.2f" % (
                ledger.spent_on(common.today()), args.daily_usd),
                "- **Agent said:** %s" % (said or "nothing"), "",
                "Record: record.md. Note: out/note.md. Transcript: transcript.jsonl.", ""]
            open(os.path.join(run_dir, "summary.md"), "w").write("\n".join(lines))
            with open(os.path.join(state, "latest.md"), "a") as latest:
                latest.write("%s  %s  %s\n" % (common.now(), key, result))
            print("\n".join(lines))
            print("run folder: %s" % run_dir)
            return code

        previous = ledger.entries().get(key) or {}
        tries = previous.get("tries", 0) + 1 if previous.get("outcome") == "transient" else 1
        if "private" in found["failed"]:
            open(os.path.join(out, "note.md"), "w").write(PRIVATE_NOTE)
            return finish("stopped: the private check failed; no agent started", 1, 0)
        ledger.write(key=key, date=common.today(), outcome="running", tries=tries,
                     cost_usd=args.per_run_usd, run_dir=run_dir)
        base, since = found["commit"], found["last_green"]
        branch = "maintain/%s" % key
        common.clone(args.remote, theirs)
        common.git(theirs, "checkout", "-q", "-B", "main", base)
        common.git(theirs, "remote", "remove", "origin")
        common.git(theirs, "config", "user.name", BOT_NAME)
        common.git(theirs, "config", "user.email", BOT_EMAIL)

        check = "python3 scripts/check.py --at main%s" % (
            " --commits %s..main" % since[:12] if since else "")
        prompt = open(common.PROMPT_FILE, encoding="utf-8").read().format(
            record="/in/record.md", out="/out", commit=base,
            since=since or "unknown", failed=", ".join(found["failed"]) or "see the record",
            check=check, branch=branch, allowed=", ".join(allowed))
        # Inside the container: /work the clone, /out what it may write, /cfg a throwaway
        # configuration folder, /in what it may only read.
        mounts = [(theirs, "/work", "rw"), (out, "/out", "rw"), (config, "/cfg", "rw"),
                  (os.path.join(run_dir, "record.md"), "/in/record.md", "ro")]
        env, pass_env = {"CLAUDE_CONFIG_DIR": "/cfg"}, []
        if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
            pass_env.append("CLAUDE_CODE_OAUTH_TOKEN")  # the value stays off the command line
        if stand_in:
            mounts.append((stand_in, "/in/stand-in.sh", "ro"))
            command = ["bash", "/in/stand-in.sh"]
            env.update(OUT="/out", BRANCH=branch, MODE=os.environ.get("STAND_IN_MODE", ""))
        else:
            cli = os.path.realpath(shutil.which("claude") or "claude")
            mounts.append((cli, "/opt/claude-bin/claude", "ro"))
            env["PATH"] = "/opt/claude-bin:/usr/bin:/bin"
            if not pass_env and common.login_file():
                # The login the tool already has, read-only, at the one path it reads.
                open(os.path.join(config, ".credentials.json"), "w").close()
                mounts.append((common.login_file(), "/cfg/.credentials.json", "ro"))
            command = ["claude", "-p", prompt, "--model", args.model,
                       "--output-format", "stream-json", "--verbose",
                       "--dangerously-skip-permissions", "--setting-sources", "user",
                       "--strict-mcp-config", "--max-budget-usd", "%.2f" % args.per_run_usd]
        name = common.container_name("agent")
        info = run_agent(common.sandboxed(command, name, mounts, env, pass_env), name, run_dir,
                         args.timeout)

        cost = info["cost_usd"] if info["cost_usd"] is not None else (0 if stand_in else args.per_run_usd)
        try:
            kind = classify(info, stand_in)
            if kind:
                result = {"auth-failed": "auth-failed: the agent could not log in",
                          "transient": "transient: a passing error stopped the agent (try %d of %d)"
                                       % (tries, intake_step.MAX_TRIES),
                          "crashed": "crashed: the agent ended without a result"}[kind]
                print((info["text"] or info["stderr"]).strip()[-300:])
                return finish(result, {"auth-failed": 3, "transient": 4, "crashed": 5}[kind], cost, info)
            said = common.safe_read(os.path.join(out, "outcome.txt")).strip().lower()
            if said == "stop":
                return finish("stopped by the agent with a note", 1, cost, info, said)
            if said != "fix":
                return finish("stopped: the agent left no outcome (%s)" % info["subtype"], 1,
                              cost, info, said)
            # The branch comes back as a bundle made in a container; from here on, no git
            # command runs in the agent's clone.
            export = os.path.join(run_dir, "export")
            os.makedirs(export)
            name = common.container_name("bundle")
            made = common.run_sandboxed(common.sandboxed(
                ["git", "-C", "/work", "bundle", "create", "/export/branch.bundle",
                 "refs/heads/%s" % branch, "^%s" % base], name,
                [(theirs, "/work", "ro"), (export, "/export", "rw")], network=False,
                cwd="/export"), name)
            final = os.path.join(run_dir, "judge")
            common.clone(args.remote, final)
            if made.returncode != 0 or not fetch_bundle(final, os.path.join(export, "branch.bundle"), branch):
                return finish("stopped: the agent said fix, but no branch %s came back" % branch,
                              1, cost, info, said)
            refusals, done = handover_step.handover(
                final, base, since, branch, found["failed"], run_dir, out, patterns, allowed,
                secrets, args.remote, args.pr_mode, args.gh_repo, args.max_lines)
            if refusals:
                return finish("stopped: hand-over refused (%s)" % "; ".join(refusals), 1, cost,
                              info, said)
            return finish("handed over: %s" % done, 0, cost, info, said)
        except Exception as error:  # anything after the agent: never read as a note
            return finish("crashed: %s: %s" % (type(error).__name__, error), 5, cost, info)


def entry():
    try:
        return main()
    except Exception:  # a crash before the agent, never read as a stop note
        traceback.print_exc()
        return 5


if __name__ == "__main__":
    sys.exit(entry())
