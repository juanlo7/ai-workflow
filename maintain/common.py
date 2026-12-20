"""What the maintain scripts share: places, the ledger, git, the container and the check.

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
    """A regular file the agent wrote, never through a link, fifo or device it planted;
    at most limit bytes."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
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
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, encoding="utf-8",
                            errors="replace", env=env or git_env(), timeout=TIMEOUT)
    if check and result.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), result.stderr.strip()))
    return result.stdout.strip()


def clone(remote, dest):
    subprocess.run(["git", "clone", "-q", "--no-local", remote, dest], check=True,
                   env=git_env(), timeout=TIMEOUT, capture_output=True)


# ------------------------------------------------------------------ the sandbox

IMAGE = "workflow-maintain-empty:local"
LABEL = "workflow-maintain.state"
STATE_LABEL = "trial"  # run.py sets it to a hash of its state folder
_SANDBOX = None


def docker(*args, timeout=60, **kwargs):
    return subprocess.run(["docker", *args], capture_output=True, text=True, timeout=timeout,
                          **kwargs)


def sandbox_works():
    """None if containers can run here, else why. Builds the empty image once, locally:
    nothing is downloaded."""
    global _SANDBOX
    if _SANDBOX is None:
        try:
            if docker("info", "--format", "{{.ServerVersion}}").returncode != 0:
                _SANDBOX = "docker is not running, or this user may not use it"
            elif docker("image", "inspect", IMAGE).returncode != 0:
                root = scratch()
                for link, target in (("bin", "usr/bin"), ("lib", "usr/lib"), ("lib64", "usr/lib64")):
                    os.symlink(target, os.path.join(root, link))
                for folder in ("etc", "tmp"):
                    os.makedirs(os.path.join(root, folder))
                tar = subprocess.run(["tar", "-C", root, "-c", "."], capture_output=True, check=True)
                remove(root)
                made = subprocess.run(["docker", "import", "-", IMAGE], input=tar.stdout,
                                      capture_output=True, timeout=120)
                _SANDBOX = "" if made.returncode == 0 else made.stderr.decode().strip()
            else:
                _SANDBOX = ""
        except (OSError, subprocess.SubprocessError) as error:
            _SANDBOX = "docker cannot run: %s" % error
    return _SANDBOX or None


def container_name(role):
    return "workflow-maintain-%s-%s-%s" % (STATE_LABEL, role, os.urandom(4).hex())


def sandboxed(command, name, mounts=(), env=None, pass_env=(), network=True, cwd="/work"):
    """The docker command that runs command in a container: an empty image with the host's
    /usr read-only, a read-only root, no capabilities, no new privileges, the user's uid,
    limits on processes, memory and CPU, an empty HOME and /tmp. It sees only mounts, a list
    of (host path, container path, "ro" or "rw"). pass_env names variables whose values the
    docker client takes from its own environment, so they never appear on a command line.
    network=False gives it none; otherwise the network stays open."""
    uid, gid = os.getuid(), os.getgid()
    args = ["docker", "run", "--rm", "--pull", "never", "--init", "--name", name,
            "--label", "%s=%s" % (LABEL, STATE_LABEL), "--cap-drop", "ALL",
            "--security-opt", "no-new-privileges", "--read-only", "--pids-limit", "256",
            "--memory", "4g", "--cpus", "2", "-u", "%d:%d" % (uid, gid),
            "--tmpfs", "/tmp:mode=1777", "--tmpfs", "/sandbox:uid=%d,mode=700" % uid,
            "-v", "/usr:/usr:ro", "-v", "/etc/ssl:/etc/ssl:ro",
            "-v", "/etc/alternatives:/etc/alternatives:ro"]
    if not network:
        args += ["--network", "none"]
    for source, target, mode in mounts:
        args += ["-v", "%s:%s:%s" % (source, target, mode)]
    base = {"HOME": "/sandbox", "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8",
            "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_NO_REPLACE_OBJECTS": "1"}
    base.update(env or {})
    for key, value in base.items():
        args += ["-e", "%s=%s" % (key, value)]
    for key in pass_env:
        args += ["-e", key]
    return args + ["-w", cwd, IMAGE, *command]


def stop(name):
    """Killing the docker client does not stop its container: stop it by name."""
    try:
        docker("rm", "-f", name, timeout=60)
    except (OSError, subprocess.SubprocessError):
        pass


def stop_leftovers():
    """Containers a crashed run of this state folder left behind."""
    listed = docker("ps", "-aq", "--filter", "label=%s=%s" % (LABEL, STATE_LABEL))
    for container in listed.stdout.split():
        docker("rm", "-f", container)
    return listed.stdout.split()


def run_sandboxed(args, name, timeout=TIMEOUT, **kwargs):
    try:
        return subprocess.run(args, capture_output=True, encoding="utf-8", errors="replace",
                              timeout=timeout, **kwargs)
    finally:
        stop(name)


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


def run_check(repo, check_py, args, patterns):
    """Run the project's check in a container with no network, on a throwaway clone of repo.

    Returns (exit code, output); 125 if the sandbox cannot run. The check comes from the
    failing commit, so it never runs with the user's environment, and it gets a copy, so
    it cannot change repo."""
    why = sandbox_works()
    if why:
        return 125, "the sandbox cannot run here: %s" % why
    work = scratch()
    try:
        copy = os.path.join(work, "repo")
        clone(repo, copy)
        for ref in git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").split():
            git(copy, "fetch", "-q", repo, "+refs/heads/%s:refs/heads/%s" % (ref, ref), check=False)
        check_dir = os.path.dirname(os.path.dirname(check_py))
        mounts = [(copy, "/repo", "rw"), (check_dir, "/check", "ro")]
        env = {}
        if patterns:
            mounts.append((patterns, "/in/patterns", "ro"))
            env["REPO_CHECK_PERSONAL"] = "/in/patterns"
        name = container_name("check")
        command = sandboxed(["python3", "-I", "/check/scripts/check.py", *args], name, mounts,
                            env, network=False, cwd="/repo")
        result = run_sandboxed(command, name)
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
    """One JSON line per event, each with a key and a run folder.

    A key is one failure: the checks that failed and the last commit on main that passed.
    Starting a run writes a line with the per-run limit as its cost, so a crash still
    counts against the day; the end writes the reported cost. Spending adds every run,
    retries of the same failure included."""

    def __init__(self, state):
        self.path = os.path.join(state, "ledger.jsonl")

    def entries(self, by="key"):
        last = {}
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    try:
                        entry = json.loads(line)
                        last[entry[by]] = entry
                    except (ValueError, KeyError, TypeError):
                        continue  # a half-written line from a crash
        return last

    def write(self, **entry):
        entry.setdefault("time", now())
        with open(self.path, "a", encoding="utf-8") as handle:
            handle.write("\n" + json.dumps(entry, sort_keys=True) + "\n")

    def spent_on(self, day):
        return sum(e.get("cost_usd") or 0 for e in self.entries("run_dir").values()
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
