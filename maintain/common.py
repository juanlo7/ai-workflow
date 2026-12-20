"""What the maintain scripts share: where state lives, the ledger, git and the check.

Only the Python standard library. See README.md.
"""

import datetime
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROTECTED_FILE = os.path.join(HERE, "protected-paths.txt")
PROMPT_FILE = os.path.join(HERE, "agent-prompt.md")


# ------------------------------------------------------------------ places

def default_state():
    state = os.environ.get("XDG_STATE_HOME") or os.path.expanduser("~/.local/state")
    return os.path.join(state, "workflow-maintain")


def outside_any_project(path):
    """None if no ancestor of path holds a repository or agent instructions, else why.

    Same rule as bench/run.py: an agent started below a project loads its instructions."""
    d = os.path.realpath(path)
    while True:
        if os.path.lexists(os.path.join(d, ".git")):
            return "%s is in the git repository at %s" % (path, d)
        for name in ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "AGENTS.override.md"):
            if os.path.lexists(os.path.join(d, name)):
                return "%s is below %s" % (path, os.path.join(d, name))
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def today():
    return datetime.date.today().isoformat()


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


# ------------------------------------------------------------------ git

def git_env(extra=None):
    """The caller's environment without its GIT_* variables."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(extra or {})
    return env


def git(repo, *args, check=True, env=None):
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True,
                            env=env or git_env())
    if check and result.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), result.stderr.strip()))
    return result.stdout.strip()


def is_local_path(url):
    return not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url) and not re.match(r"^[^/]+@[^/]+:", url)


# ------------------------------------------------------------------ the check

def trusted_check(repo, rev, dest):
    """Copy scripts/ as it is at rev into dest, so a branch cannot change what judges it."""
    os.makedirs(dest, exist_ok=True)
    archive = subprocess.run(["git", "-C", repo, "archive", rev, "scripts"],
                             capture_output=True, env=git_env())
    if archive.returncode != 0:
        raise RuntimeError("no scripts/ at %s: %s" % (rev, archive.stderr.decode().strip()))
    subprocess.run(["tar", "-x", "-C", dest], input=archive.stdout, check=True)
    return os.path.join(dest, "scripts", "check.py")


def run_check(repo, check_py, args, patterns):
    """Run the project's check; returns (exit code, output)."""
    env = git_env()
    env.pop("REPO_CHECK_PERSONAL", None)
    if patterns:
        env["REPO_CHECK_PERSONAL"] = patterns
    result = subprocess.run([sys.executable, "-I", check_py, *args], cwd=repo,
                            capture_output=True, text=True, env=env)
    return result.returncode, result.stdout + result.stderr


def failed_checks(output):
    """The checks a check.py output says failed; also inside CI log lines, after their prefix."""
    return sorted(set(re.findall(r"(?:^|\s)FAIL (\w+)[ \t\r]*$", output, re.M)))


# ------------------------------------------------------------------ quoting outside text

ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")


def quote(text, limit=20000):
    """Outside text as a fenced block nothing inside can close, cut to limit characters."""
    text = ANSI.sub("", text).replace("\r\n", "\n")
    if len(text) > limit:
        text = text[:limit] + "\n[... cut at %d characters]" % limit
    longest = max([len(m) for m in re.findall(r"`+", text)] + [2])
    fence = "`" * max(3, longest + 1)
    return "%s text\n%s\n%s" % (fence, text.rstrip("\n"), fence)


# ------------------------------------------------------------------ the ledger

class Ledger:
    """One JSON line per event; the last line for a key is its state.

    A key is one failed run. Starting a run writes a line with the per-run limit as its
    cost, so a crash still counts against the day; the end writes the reported cost."""

    def __init__(self, state):
        self.path = os.path.join(state, "ledger.jsonl")
        os.makedirs(state, exist_ok=True)

    def entries(self):
        last = {}
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as handle:
                for line in handle:
                    if line.strip():
                        entry = json.loads(line)
                        last[entry["key"]] = entry
        return last

    def write(self, **entry):
        entry.setdefault("time", now())
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, sort_keys=True) + "\n")

    def spent_on(self, day):
        return sum(e.get("cost_usd") or 0 for e in self.entries().values()
                   if e.get("date") == day)


class Lock:
    """Only one maintain run at a time on this machine, per state folder."""

    def __init__(self, state):
        os.makedirs(state, exist_ok=True)
        self.handle = open(os.path.join(state, "lock"), "w")

    def __enter__(self):
        try:
            fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            sys.exit("Another maintain run holds the lock; nothing started.")
        return self

    def __exit__(self, *exc):
        fcntl.flock(self.handle, fcntl.LOCK_UN)


def scratch():
    return tempfile.mkdtemp(prefix="maintain-")


def remove(path):
    shutil.rmtree(path, ignore_errors=True)
