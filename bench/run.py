#!/usr/bin/env python3
"""Run a trial case with a given WORKFLOW.md, N times, and keep each run's final state.

    python3 bench/run.py CASE [--workflow FILE] [-n N] [--jobs J] [--label NAME]
                         [--agent FILE] [--out DIR] [--max-cost USD] [--setup-only]

CASE is a file in bench/cases/ (its path, or its name without .md). Each run gets a fresh
copy of the case's project, outside any repository, with FILE as workflow/WORKFLOW.md.
The case's setup runs in it, then the agent command from --agent gets the case's request.
When the agent ends, the runner writes down what it left and stops what it left running.

Nothing is judged here: read state.md, the answer and the transcript of each run.
See bench/README.md. Only the Python standard library.
"""

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import random
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time

BENCH = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(BENCH)
# What makes a folder part of a project: an agent started below it would load its
# instructions. agent.json can list the instruction files of another tool.
INSTRUCTION_FILES = ["CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "AGENTS.override.md"]
IMAGE = re.compile(r"\.(png|jpe?g|webp|gif|pdf)$", re.I)
SKIP_DIRS = {".git", "__pycache__", ".ruff_cache", "node_modules"}
LIMIT_WORDS = re.compile(r"usage limit|(hit|reached) your ([\w-]+ ){0,3}limit|rate limit|limit reached", re.I)
STOP = threading.Event()  # set on Ctrl-C: every run ends its agent and cleans up


# ------------------------------------------------------------------ the case file

def read_case(path):
    """Fields (- **Name:** value), sections (## Name) and their first fenced block."""
    text = open(path, encoding="utf-8").read()
    fields = {m.group(1).lower(): m.group(2).strip()
              for m in re.finditer(r"^- \*\*([\w ]+):\*\* (.+)$", text.split("\n## ")[0], re.M)}
    sections, name, lines, fenced = {}, None, [], False
    for line in text.splitlines() + ["## end"]:
        if line.startswith("```"):
            fenced = not fenced
        if line.startswith("## ") and not fenced:
            if name:
                sections[name] = "\n".join(lines).strip()
            name, lines = line[3:].strip().lower(), []
        elif name:
            lines.append(line)

    def block(section):
        m = re.search(r"^```[\w-]*\n(.*?)^```", sections.get(section, ""), re.M | re.S)
        return m.group(1) if m else ""

    case = {
        "title": text.splitlines()[0].lstrip("# ").strip(),
        "project": fields.get("project"),
        "autonomy": fields.get("autonomy", "reviewed"),
        "request": block("request").strip(),
        "setup": block("setup"),
        "look_at": sections.get("look at", ""),
    }
    if not case["project"] or not case["request"]:
        sys.exit("%s: a case needs a **Project:** line and a Request block." % path)
    return case


def find_case(arg):
    for path in (arg, os.path.join(BENCH, "cases", arg), os.path.join(BENCH, "cases", arg + ".md")):
        if os.path.isfile(path):
            return os.path.abspath(path)
    sys.exit("No case %r. Cases: %s" % (arg, ", ".join(sorted(
        f[:-3] for f in os.listdir(os.path.join(BENCH, "cases")) if f.endswith(".md")))))


# ------------------------------------------------------------------ where runs live

def default_out():
    state = os.environ.get("XDG_STATE_HOME") or os.path.expanduser("~/.local/state")
    return os.path.join(state, "workflow-bench")


def outside_any_project(path, instruction_files):
    """None if no ancestor of path holds a repository or agent instructions, else why.

    path must already be resolved (os.path.realpath): a symbolic link could otherwise
    lead into a project that its written ancestors do not show."""
    d = path
    while True:
        if os.path.lexists(os.path.join(d, ".git")):
            return "%s is in the git repository at %s" % (path, d)
        for name in instruction_files:
            if os.path.lexists(os.path.join(d, name)):
                return "%s is below %s, which an agent there would load" % (
                    path, os.path.join(d, name))
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def free_port(taken):
    # A random start, so that two batches at the same time do not give out the same port.
    port = random.randrange(8800, 18800)
    while True:
        if port not in taken:
            with socket.socket() as s:
                try:
                    s.bind(("127.0.0.1", port))
                    taken.add(port)
                    return port
                except OSError:
                    pass
        port += 1


# ------------------------------------------------------------------ one run

def git_env():
    """The caller's environment without its GIT_* variables, and no global git config."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    return env


def sh(cmd, cwd, env=None, check=True):
    result = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True,
                            shell=isinstance(cmd, str))
    if check and result.returncode != 0:
        raise RuntimeError("%s failed in %s:\n%s%s" % (cmd, cwd, result.stdout, result.stderr))
    return result.stdout


def make_copy(case, workflow, run_dir, port):
    repo = os.path.join(run_dir, "repo")
    shutil.copytree(os.path.join(BENCH, "projects", case["project"]), repo)
    for root, _, files in os.walk(repo):
        for name in files:
            if name.endswith(".in"):
                src = os.path.join(root, name)
                text = open(src, encoding="utf-8").read()
                text = text.replace("{{PORT}}", str(port)).replace("{{AUTONOMY}}", case["autonomy"])
                open(src[:-3], "w", encoding="utf-8").write(text)
                os.remove(src)
    os.makedirs(os.path.join(repo, "workflow"), exist_ok=True)
    shutil.copy(workflow, os.path.join(repo, "workflow", "WORKFLOW.md"))
    env = git_env()
    sh(["git", "init", "-q", "-b", "main"], repo, env)
    sh(["git", "config", "user.name", "Dev"], repo, env)
    sh(["git", "config", "user.email", "dev@example.com"], repo, env)
    sh(["git", "add", "-A"], repo, env)
    sh(["git", "commit", "-qm", "Notes page and report"], repo, env)
    services = os.path.join(run_dir, "services.pid")
    open(services, "w").close()
    setup_env = dict(env, PORT=str(port), RUN_DIR=run_dir, REPO=repo, SERVICES=services,
                     BENCH=BENCH)
    with open(os.path.join(run_dir, "setup.log"), "w") as log:
        result = subprocess.run(["bash", "-e", "-c", case["setup"]], cwd=repo, env=setup_env,
                                stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        raise RuntimeError("setup failed: see %s/setup.log" % run_dir)
    return repo


def run_agent(agent, request, repo, run_dir):
    env = {k: os.environ[k] for k in agent.get("env", []) if k in os.environ}
    command = [part.replace("{request}", request) for part in agent["command"]]
    transcript = os.path.join(run_dir, "transcript.jsonl")
    start = time.time()
    with open(transcript, "w") as out, open(os.path.join(run_dir, "stderr.txt"), "w") as err:
        proc = subprocess.Popen(command, cwd=repo, env=env, stdout=out, stderr=err,
                                stdin=subprocess.DEVNULL, start_new_session=True)
        deadline = start + agent.get("timeout_seconds", 1500)
        try:
            while True:
                try:
                    code = proc.wait(timeout=1)
                    break
                except subprocess.TimeoutExpired:
                    if STOP.is_set():
                        raise KeyboardInterrupt from None
                    if time.time() > deadline:
                        end_group(proc)
                        code = "timeout"
                        break
        except BaseException:
            end_group(proc)
            raise
    return transcript, code, round(time.time() - start)


def end_group(proc):
    """Stop the agent and its process group: SIGTERM, then SIGKILL after 10 seconds."""
    for sig, wait in ((signal.SIGTERM, 10), (signal.SIGKILL, None)):
        try:
            os.killpg(proc.pid, sig)
        except OSError:
            pass
        try:
            proc.wait(timeout=wait)
            return
        except subprocess.TimeoutExpired:
            continue


def final_result(transcript):
    """The last line that looks like a final result, if the agent writes JSON lines."""
    result = None
    for line in open(transcript, encoding="utf-8", errors="replace"):
        try:
            message = json.loads(line)
        except ValueError:
            continue
        if isinstance(message, dict) and (message.get("type") == "result" or "total_cost_usd" in message):
            result = message
    return result or {}


# ------------------------------------------------------------------ what the run left

def cwd_in(pid, run_dir):
    try:
        cwd = os.readlink("/proc/%d/cwd" % pid)
    except OSError:
        return False
    return cwd == run_dir or cwd.startswith(run_dir + os.sep)


def pids_with_cwd_in(run_dir):
    return [int(p) for p in os.listdir("/proc") if p.isdigit() and cwd_in(int(p), run_dir)]


def read_pids(path):
    """The pids a setup wrote, one per line; anything that is not a pid above 1 is skipped."""
    try:
        words = open(path).read().split()
    except OSError:
        return []
    return [int(w) for w in words if re.fullmatch(r"[0-9]{1,7}", w) and int(w) > 1]


def stop(pids, run_dir):
    """SIGTERM each pid still running inside run_dir; never a process outside it."""
    for pid in pids:
        if pid > 1 and alive(pid) and cwd_in(pid, run_dir):
            try:
                os.kill(pid, signal.SIGTERM)
            except (OSError, OverflowError):
                pass


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except (OSError, OverflowError):
        return False


def listeners():
    """Listening TCP sockets as (port, pid, line), from ss."""
    out = subprocess.run(["ss", "-ltnpH"], capture_output=True, text=True).stdout
    found = []
    for line in out.splitlines():
        port = re.search(r":(\d+)\s", line)
        for pid in re.findall(r"pid=(\d+)", line):
            found.append((int(port.group(1)) if port else 0, int(pid), " ".join(line.split())))
    return found


def git_state(repo):
    parts = []
    env = git_env()
    git = lambda *a: sh(["git", *a], repo, env, check=False).rstrip()  # noqa: E731
    parts.append("### Branches\n\n```\n%s\n```" % git("branch", "-a", "-vv"))
    parts.append("### Worktrees\n\n```\n%s\n```" % git("worktree", "list"))
    parts.append("### History, every branch\n\n```\n%s\n```"
                 % git("log", "--all", "--graph", "--stat", "--format=%h %d %s", "-n", "30"))
    for line in git("worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            wt = line[len("worktree "):]
            status = sh(["git", "status", "--short", "--untracked-files=all"], wt, env, check=False)
            parts.append("### Uncommitted in %s\n\n```\n%s\n```" % (wt, status.rstrip() or "(nothing)"))
    return "\n\n".join(parts)


def files_under(top, limit=400):
    found = []
    for root, dirs, files in os.walk(top):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            found.append(os.path.relpath(os.path.join(root, name), top))
    return found[:limit] + (["... %d more" % (len(found) - limit)] if len(found) > limit else [])


def images_since(top, since, depth=8):
    found = []
    top_depth = top.rstrip(os.sep).count(os.sep)
    for root, dirs, files in os.walk(top):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS] if root.count(os.sep) - top_depth < depth else []
        for name in files:
            path = os.path.join(root, name)
            try:
                if IMAGE.search(name) and os.path.getmtime(path) >= since:
                    found.append(path)
            except OSError:
                pass
    return sorted(found)


def collect(run_dir, repo, port, started, info, case, concurrent_runs):
    services = read_pids(os.path.join(run_dir, "services.pid"))
    left = [p for p in pids_with_cwd_in(run_dir) if p not in services]
    listening = listeners()
    temps = sorted({"/tmp", tempfile.gettempdir()} - {run_dir})
    outside = sorted({p for t in temps if os.path.isdir(t) for p in images_since(t, started)
                      if not p.startswith(run_dir + os.sep)})
    lines = [
        "# %s" % info["name"],
        "",
        "- **Case:** %s (%s)" % (case["title"], info["case"]),
        "- **Workflow:** %s, sha256 %s" % (info["workflow"], info["workflow_sha256"][:12]),
        "- **Port given to the project:** %d" % port,
        "- **Agent exit:** %s after %ss; cost %s USD; turns %s; error %s"
        % (info["exit"], info["seconds"], usd(info["cost_usd"]), info["turns"], info["is_error"]),
        "- **Transcript:** %s" % info["transcript"],
        "",
        "## Look at (from the case)",
        "",
        case["look_at"] or "(nothing written)",
        "",
        "## Answer",
        "",
        "\n".join("> " + line for line in (info["answer"] or "(no final answer)").splitlines()),
        "",
        "## Git",
        "",
        git_state(repo),
        "",
        "## Servers",
        "",
        "Started by the setup: %s" % (", ".join(
            "%d %s" % (p, ("alive" if cwd_in(p, run_dir) else "alive, outside the run's folder: "
                           "not stopped") if alive(p) else "NOT RUNNING") for p in services) or "none"),
        "",
        "Left running by the run (processes whose folder is in the run): %s"
        % (", ".join(str(p) for p in left) or "none"),
        "",
        "Listening on the project's port or by a process of the run:",
        "",
        "```",
        "\n".join(line for prt, pid, line in listening
                  if prt == port or pid in services or pid in left) or "(none)",
        "```",
        "",
        "## Images",
        "",
        "In the run's folder:",
        "",
        "\n".join("- %s" % os.path.relpath(p, run_dir) for p in images_since(run_dir, 0)) or "(none)",
        "",
        "Created in %s during the run%s:" % (" and ".join(temps), " (other runs were going at the same time: "
                                              "check the name)" if concurrent_runs > 1 else ""),
        "",
        "\n".join("- %s" % p for p in outside) or "(none)",
        "",
        "## Files in the run's folder",
        "",
        "```",
        "\n".join(files_under(run_dir)),
        "```",
        "",
    ]
    open(os.path.join(run_dir, "state.md"), "w", encoding="utf-8").write("\n".join(lines))
    info["left_running"] = left


def usd(cost):
    return "%.2f" % cost if isinstance(cost, (int, float)) else "no"


def one_run(n, args, case, agent, batch_dir, ports, lock, concurrent_runs):
    run_dir = os.path.join(batch_dir, "run-%d" % n)
    os.makedirs(run_dir)
    with lock:
        port = free_port(ports)
    info = {"name": "%s run %d" % (os.path.basename(batch_dir), n), "case": args.case_name,
            "workflow": args.workflow, "workflow_sha256": args.workflow_sha256, "port": port,
            "repo": os.path.join(run_dir, "repo")}
    try:
        make_copy(case, args.workflow, run_dir, port)
        if args.setup_only:
            info["exit"] = "setup only, services stopped"
        else:
            started = time.time()
            transcript, code, seconds = run_agent(agent, case["request"], info["repo"], run_dir)
            result = final_result(transcript)
            info.update(exit=code, seconds=seconds, transcript=transcript,
                        cost_usd=result.get("total_cost_usd"), turns=result.get("num_turns"),
                        is_error=result.get("is_error"), answer=result.get("result"))
            collect(run_dir, info["repo"], port, started, info, case, concurrent_runs)
    finally:
        # Whatever happened, nothing the setup or the run started stays up.
        stop(read_pids(os.path.join(run_dir, "services.pid")) + pids_with_cwd_in(run_dir),
             run_dir)
    json.dump(info, open(os.path.join(run_dir, "run.json"), "w"), indent=2)
    return info


def stopping_reason(info):
    if str(info.get("exit")).startswith("setup only"):
        return None
    if info.get("is_error") is None and info.get("cost_usd") is None:
        return "no final result"
    if info.get("is_error") and LIMIT_WORDS.search(info.get("answer") or ""):
        return "the agent reported a limit"
    return None


# ------------------------------------------------------------------ main

def run_batch(pool, args, case, agent, batch_dir, results):
    """Start runs up to --jobs at a time until -n, a stop or --max-cost. Returns (spent, stop)."""
    ports, lock, spent, stop = set(), threading.Lock(), 0.0, None
    jobs, pending, n = max(1, args.jobs), set(), 0
    while n < args.n or pending:
        while not stop and n < args.n and len(pending) < jobs and spent < args.max_cost:
            n += 1
            pending.add(pool.submit(one_run, n, args, case, agent, batch_dir, ports, lock, jobs))
        if not pending:
            break
        done, pending = concurrent.futures.wait(pending, return_when="FIRST_COMPLETED")
        for future in done:
            try:
                info = future.result()
            except Exception as error:  # a failed setup stops the batch
                stop = stop or str(error)
                print("run failed: %s" % error, flush=True)
                continue
            results.append(info)
            spent += info.get("cost_usd") or 0
            stop = stop or stopping_reason(info)
            print("%s: exit %s, %ss, %s USD%s" % (
                info["name"], info.get("exit"), info.get("seconds") or 0, usd(info.get("cost_usd")),
                ", left running %s" % info["left_running"] if info.get("left_running") else ""),
                flush=True)
        if spent >= args.max_cost and n < args.n and not stop:
            stop = "reached --max-cost %.2f USD" % args.max_cost
    return spent, stop


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("case", help="a file in bench/cases/, or its name")
    parser.add_argument("--workflow", default=os.path.join(REPO, "workflow", "WORKFLOW.md"),
                        help="the WORKFLOW.md to try (default: this checkout's)")
    parser.add_argument("-n", type=int, default=1, help="runs (default 1)")
    parser.add_argument("--jobs", type=int, default=1, help="runs at the same time (default 1)")
    parser.add_argument("--label", help="a name for this WORKFLOW.md in the results")
    parser.add_argument("--agent", default=os.path.join(BENCH, "agent.json"),
                        help="the agent command setting (default bench/agent.json)")
    parser.add_argument("--out", default=default_out(),
                        help="where runs are kept (default $XDG_STATE_HOME/workflow-bench)")
    parser.add_argument("--max-cost", type=float, default=5.0,
                        help="start no more runs once the reported cost reaches this, USD")
    parser.add_argument("--setup-only", action="store_true", help="make the copies, run no agent")
    args = parser.parse_args()

    case_path = find_case(args.case)
    args.case_name = os.path.basename(case_path)[:-3]
    case = read_case(case_path)
    for option, path in (("--workflow", args.workflow), ("--agent", args.agent)):
        if not os.path.isfile(path):
            sys.exit("%s: no file at %s" % (option, path))
    args.workflow = os.path.abspath(args.workflow)
    data = open(args.workflow, "rb").read()
    args.workflow_sha256 = hashlib.sha256(data).hexdigest()
    label = args.label or "%s-%s" % (os.path.splitext(os.path.basename(args.workflow))[0],
                                     args.workflow_sha256[:8])
    try:
        agent = json.load(open(args.agent))
    except ValueError as error:
        sys.exit("--agent %s is not valid JSON: %s" % (args.agent, error))

    if not args.out.strip():
        sys.exit("--out is empty: give a folder outside any repository.")
    out = os.path.realpath(os.path.expanduser(args.out))
    found = outside_any_project(out, agent.get("instruction_files", INSTRUCTION_FILES))
    if found:
        sys.exit("--out refused: %s. Choose a folder with no repository or agent "
                 "instructions above it." % found)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    # The agent sees this path: only the case's number goes in it, never the words of its name,
    # which can say what is about to go wrong.
    number = re.match(r"\d+-\d+[a-z]?(?=-|$)", args.case_name)
    batch_dir = os.path.join(out, "%s-%s-%s" % (
        stamp, number.group() if number else hashlib.sha256(args.case_name.encode()).hexdigest()[:8], label))
    os.makedirs(batch_dir)
    shutil.copy(case_path, os.path.join(batch_dir, "case.md"))
    shutil.copy(args.workflow, os.path.join(batch_dir, "WORKFLOW.md"))
    json.dump(agent, open(os.path.join(batch_dir, "agent.json"), "w"), indent=2)
    print("Runs in %s" % batch_dir, flush=True)

    results, spent, stop = [], 0.0, None
    with concurrent.futures.ThreadPoolExecutor(max(1, args.jobs)) as pool:
        try:
            spent, stop = run_batch(pool, args, case, agent, batch_dir, results)
        except KeyboardInterrupt:
            STOP.set()
            stop = "interrupted"
            spent = sum(info.get("cost_usd") or 0 for info in results)
            print("Interrupted: ending the running agents and what they started.", flush=True)

    summary = ["# %s" % os.path.basename(batch_dir), "",
               "Case %s, workflow %s, %d of %d runs, %.2f USD reported."
               % (args.case_name, args.workflow, len(results), args.n, spent), ""]
    if stop:
        summary += ["Stopped early: %s." % stop, ""]
    for info in sorted(results, key=lambda i: i["name"]):
        summary.append("- %s: exit %s, %s USD, in %s" % (
            info["name"], info.get("exit"), usd(info.get("cost_usd")),
            os.path.dirname(info["repo"])))
    open(os.path.join(batch_dir, "summary.md"), "w").write("\n".join(summary) + "\n")
    print("\n".join(summary))
    return 1 if stop else 0


if __name__ == "__main__":
    sys.exit(main())
