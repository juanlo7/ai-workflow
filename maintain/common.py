"""What the maintain scripts share: places, the ledger, git, the sandbox and the check.

Only the Python standard library. See README.md.
"""

import datetime
import fcntl
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED_FILE = os.path.join(HERE, "allowed-paths.txt")
PROMPT_FILE = os.path.join(HERE, "agent-prompt.md")
TIMEOUT = 300  # seconds for any git, gh or check command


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


def scratch():
    return tempfile.mkdtemp(prefix="maintain-")


def remove(path):
    shutil.rmtree(path, ignore_errors=True)


def safe_read(path, limit=20000):
    """A regular file the agent wrote, never through a link it planted; at most limit bytes."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    except OSError:
        return ""
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            return ""
        return handle.read(limit).decode("utf-8", "replace")


# ------------------------------------------------------------------ git, on the host

def git_env(extra=None):
    """For git on the host: no GIT_* from the caller, no global or system configuration,
    no replace objects."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    env.update(extra or {})
    return env


def git(repo, *args, check=True, env=None):
    """git in a repository this loop made itself, never in the agent's clone."""
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True,
                            env=env or git_env(), timeout=TIMEOUT)
    if check and result.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), result.stderr.strip()))
    return result.stdout.strip()


def clone(remote, dest):
    subprocess.run(["git", "clone", "-q", "--no-local", remote, dest], check=True,
                   env=git_env(), timeout=TIMEOUT, capture_output=True)


def is_local_path(url):
    return os.path.isdir(url)


# ------------------------------------------------------------------ the sandbox

_SANDBOX = None


def sandbox_works():
    """Whether bwrap can make the namespaces it needs here (None if it can, else why)."""
    global _SANDBOX
    if _SANDBOX is None:
        if not shutil.which("bwrap"):
            _SANDBOX = "bwrap is not installed"
        else:
            r = subprocess.run(["bwrap", "--ro-bind", "/", "/", "--unshare-pid", "true"],
                               capture_output=True, text=True)
            _SANDBOX = "" if r.returncode == 0 else (r.stderr.strip() or "bwrap failed")
    return _SANDBOX or None


def sandboxed(command, rw=(), ro=(), env=None, cwd=None):
    """command inside bwrap: read-only system, empty HOME, /run and /tmp, its own process
    namespace, ended with its parent. Only the paths in rw and ro are visible, at the same
    place as outside. The network stays open."""
    home = "/home/agent"
    args = ["bwrap", "--ro-bind", "/usr", "/usr", "--ro-bind", "/etc", "/etc"]
    for link in ("bin", "lib", "lib64", "sbin"):
        if os.path.islink("/" + link):
            args += ["--symlink", os.readlink("/" + link), "/" + link]
    args += ["--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--tmpfs", "/run",
             "--tmpfs", "/home", "--dir", home]
    if os.path.isdir("/run/systemd/resolve"):  # where /etc/resolv.conf points on this system
        args += ["--ro-bind", "/run/systemd/resolve", "/run/systemd/resolve"]
    for path in ro:
        args += ["--ro-bind", path, path]
    for path in rw:
        args += ["--bind", path, path]
    args += ["--unshare-pid", "--unshare-ipc", "--unshare-uts", "--die-with-parent",
             "--new-session", "--clearenv"]
    base = {"HOME": home, "PATH": "/usr/local/bin:/usr/bin:/bin", "LANG": "C.UTF-8",
            "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_NO_REPLACE_OBJECTS": "1"}
    base.update(env or {})
    for key, value in base.items():
        args += ["--setenv", key, value]
    if cwd:
        args += ["--chdir", cwd]
    return args + ["--", *command]


def host_fallback(command, env=None):
    """Only for stand-in agents in trials, when bwrap cannot run: the same command with a
    scrubbed environment, and nothing isolated. A real agent or check never uses this."""
    base = {"HOME": os.environ.get("HOME", "/"), "PATH": "/usr/local/bin:/usr/bin:/bin",
            "LANG": "C.UTF-8", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_NO_REPLACE_OBJECTS": "1"}
    base.update(env or {})
    return command, base


# ------------------------------------------------------------------ the check

def trusted_check(repo, rev, dest):
    """Copy scripts/ as it is at rev, from a clone this loop made, into dest."""
    os.makedirs(dest, exist_ok=True)
    archive = subprocess.run(["git", "-C", repo, "archive", rev, "scripts"],
                             capture_output=True, env=git_env(), timeout=TIMEOUT)
    if archive.returncode != 0:
        raise RuntimeError("no scripts/ at %s: %s" % (rev, archive.stderr.decode().strip()))
    subprocess.run(["tar", "-x", "-C", dest], input=archive.stdout, check=True, timeout=TIMEOUT)
    return os.path.join(dest, "scripts", "check.py")


def run_check(repo, check_py, args, patterns, allow_host=False):
    """Run the project's check in the sandbox, on a throwaway clone of repo.

    Returns (exit code, output). The check comes from the failing commit, so it never
    runs with the user's environment; and it gets a copy, so it cannot change repo."""
    work = scratch()
    try:
        copy = os.path.join(work, "repo")
        clone(repo, copy)
        for ref in git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").split():
            git(copy, "fetch", "-q", repo, "+refs/heads/%s:refs/heads/%s" % (ref, ref), check=False)
        command = ["python3", "-I", check_py, *args]
        env = {"REPO_CHECK_PERSONAL": patterns} if patterns else {}
        ro = [os.path.dirname(os.path.dirname(check_py))] + ([patterns] if patterns else [])
        why = sandbox_works()
        if why is None:
            command, run_env = sandboxed(command, rw=[copy], ro=ro, env=env, cwd=copy), None
        elif allow_host:
            command, run_env = host_fallback(command, env)
        else:
            return 125, "the sandbox cannot run here: %s" % why
        result = subprocess.run(command, cwd=copy, env=run_env, capture_output=True, text=True,
                                timeout=TIMEOUT)
        return result.returncode, result.stdout + result.stderr
    finally:
        remove(work)


def failed_checks(output):
    """The checks a check.py output says failed; also inside CI log lines, after their prefix."""
    return sorted(set(re.findall(r"(?:^|\s)FAIL (\w+)[ \t\r]*$", output, re.M)))


# ------------------------------------------------------------------ outside text and secrets

ANSI = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")


def quote(text, limit=20000):
    """Outside text as a fenced block nothing inside can close. A long text keeps its end,
    where a check prints its result."""
    text = ANSI.sub("", text).replace("\r\n", "\n")
    if len(text) > limit:
        text = "[... first %d characters cut]\n" % (len(text) - limit) + text[-limit:]
    longest = max([len(m) for m in re.findall(r"`+", text)] + [2])
    fence = "`" * max(3, longest + 1)
    return "%s text\n%s\n%s" % (fence, text.rstrip("\n"), fence)


CREDENTIAL = re.compile(
    r"sk-ant-[A-Za-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|AKIA[0-9A-Z]{16}|xox[abprs]-[A-Za-z0-9-]{10,}"
    r"|(?i:(?:token|secret|password|api[_-]?key)\s*[:=]\s*\S{16,})")


def known_secrets():
    """Values this run must never publish: the agent's token, from the environment or the
    login file. Kept in memory, never written."""
    found = []
    if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
        found.append(os.environ["CLAUDE_CODE_OAUTH_TOKEN"])
    path = login_file()
    if path:
        try:
            def walk(value):
                if isinstance(value, dict):
                    for v in value.values():
                        walk(v)
                elif isinstance(value, str) and len(value) >= 20:
                    found.append(value)
            walk(json.load(open(path)))
        except (OSError, ValueError):
            pass
    return found


def login_file():
    folder = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    path = os.path.join(folder, ".credentials.json")
    return path if os.path.isfile(path) else None


def secrets_in(text, secrets):
    """Why text must not be published, or None."""
    if any(s and s in text for s in secrets):
        return "the agent's token"
    match = CREDENTIAL.search(text)
    return "something that looks like a credential" if match else None


# ------------------------------------------------------------------ the ledger

class Ledger:
    """One JSON line per event; the last line for a key is its state.

    A key is one failure: the checks that failed and the last commit on main that passed.
    Starting a run writes a line with the per-run limit as its cost, so a crash still
    counts against the day; the end writes the reported cost."""

    def __init__(self, state):
        self.path = os.path.join(state, "ledger.jsonl")

    def entries(self):
        last = {}
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    try:
                        entry = json.loads(line)
                        last[entry["key"]] = entry
                    except (ValueError, KeyError, TypeError):
                        continue  # a half-written line from a crash
        return last

    def write(self, **entry):
        entry.setdefault("time", now())
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write("\n" + json.dumps(entry, sort_keys=True) + "\n")

    def spent_on(self, day):
        return sum(e.get("cost_usd") or 0 for e in self.entries().values()
                   if e.get("date") == day)


class Lock:
    """Only one maintain run at a time on this machine, per state folder."""

    def __init__(self, state):
        self.handle = open(os.path.join(state, "lock"), "w")

    def __enter__(self):
        try:
            fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("refused: another maintain run holds the lock; nothing started.")
            sys.exit(2)
        return self

    def __exit__(self, *exc):
        fcntl.flock(self.handle, fcntl.LOCK_UN)
