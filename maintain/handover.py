"""Steps 5 and 6: rebuild the fix as one commit, prove it, then refuse or push a draft.

Called by run.py on a clone it made itself after the agent ended, holding the agent's
branch fetched from a bundle. No git command runs in the agent's clone, and nothing of
the agent's history is pushed: only its final tree, rebuilt from the failing commit file
by file so that the diff below shows every entry of it, as one new commit on the failing
commit, with a fixed identity and a message this script writes. Every check judges that
rebuilt commit.

Refuses, and pushes nothing, when:
  - the tree changes a path outside allowed-paths.txt (loaded before the agent
    started), or anything but a regular file with mode 100644, on either side
  - it changes more than max_lines lines
  - no personal pattern is left once comments are dropped: the privacy check would not run
  - the check, copied from the failing commit and run in a container with no network,
    does not fail on the failing commit, or does not pass, privacy included, on the new
    commit (the before and after)
  - the draft or the diff holds the agent's token or what looks like a credential, or
    matches a personal pattern
  - pr_mode is "file" and the remote is not an existing local folder

Never force-pushes, merges, or touches any branch but its own.
"""

import fnmatch
import os
import re
import subprocess

import common

BOT = {"GIT_AUTHOR_NAME": "maintain loop", "GIT_AUTHOR_EMAIL": "maintain-loop@noreply.invalid",
       "GIT_COMMITTER_NAME": "maintain loop", "GIT_COMMITTER_EMAIL": "maintain-loop@noreply.invalid"}


def load_allowed(path=common.ALLOWED_FILE):
    with open(path, encoding="utf-8") as handle:
        return [l.strip() for l in handle if l.strip() and not l.lstrip().startswith("#")]


def allowed(path, patterns):
    parts = path.split("/")
    for pattern in patterns:
        pieces = pattern.split("/")
        if len(pieces) == len(parts) and all(fnmatch.fnmatchcase(a, b) for a, b in zip(parts, pieces)):
            return True
    return False


def changes(repo, old, new):
    """(old mode, new mode, path) for each path that differs between two commits."""
    out = subprocess.run(["git", "-C", repo, "diff-tree", "-r", "-z", "--no-renames", old, new],
                         capture_output=True, env=common.git_env(), check=True,
                         timeout=common.TIMEOUT).stdout
    fields = out.decode("utf-8", "surrogateescape").split("\0")
    return [(meta[1:].split()[0], meta[1:].split()[1], path)
            for meta, path in zip(fields[0::2], fields[1::2]) if meta.startswith(":")]


def personal(patterns):
    """The compiled personal patterns; none if the file is missing, empty or invalid."""
    try:
        lines = open(patterns, encoding="utf-8-sig").read().splitlines()
        return [re.compile(l.strip(), re.I) for l in lines
                if l.strip() and not l.lstrip().startswith("#")]
    except (OSError, TypeError, re.error, UnicodeDecodeError):
        return []


def read(path):
    return open(path, encoding="utf-8", errors="replace").read() if os.path.exists(path) else ""


def draft_text(record, out):
    note = common.safe_read(os.path.join(out, "note.md")).strip() or "(no note)"
    return "\n".join([
        "Draft opened by the maintain loop (maintain/ in this repository). Nobody has "
        "integrated it: it waits for the user.",
        "",
        "## The agent's note, quoted",
        "",
        common.quote(note, 3000),
        "",
        "## Before and after, run by a script",
        "",
        common.quote(read(os.path.join(record, "before.txt")), 6000),
        "",
        common.quote(read(os.path.join(record, "after.txt")), 6000),
        "",
        "## The record",
        "",
        read(os.path.join(record, "record.md")).split("\n", 1)[-1].strip(),
    ]) + "\n"


def prove(clean, base, sha, since, patterns, record):
    scratch = common.scratch()
    try:
        check = common.trusted_check(clean, base, scratch)
        runs = []
        for name, args in (("before", ["--at", base] + (["--commits", "%s..%s" % (since, base)] if since else [])),
                           ("after", ["--at", sha, "--commits", "%s..%s" % (base, sha)])):
            code, text = common.run_check(clean, check, args, patterns)
            with open(os.path.join(record, name + ".txt"), "w", encoding="utf-8") as handle:
                handle.write("$ python3 scripts/check.py %s   (scripts/ as at %s, in a container with no network)\n%s\nexit %d\n"
                             % (" ".join(args), base[:12], text, code))
            runs.append((code, text))
    finally:
        common.remove(scratch)
    (before_code, before), (after_code, after) = runs
    problems = []
    if before_code in (0, 125):
        problems.append("the failure was not reproduced on the failing commit")
    if "private" in common.failed_checks(before):  # the draft would quote where it is
        problems.append("the private check fails since the last green commit")
    if after_code != 0 or "ok   private" not in after or "note: no personal patterns" in after:
        problems.append("the check does not pass on the fix, privacy included: %s"
                        % (", ".join(common.failed_checks(after)) or after.strip()[-200:]))
    return problems


def rebuild(clean, base, tree):
    """The tree again, built from base by applying each file the diff to tree names, so
    that every entry of what is pushed appears in the diff the checks judge (no empty
    trees, no modes git would otherwise write back as they were)."""
    out = subprocess.run(["git", "-C", clean, "diff-tree", "-r", "-z", "--no-renames", base, tree],
                         capture_output=True, env=common.git_env(), check=True,
                         timeout=common.TIMEOUT).stdout.split(b"\0")
    entries = b"".join(b"%s %s\t%s\0" % (meta.split()[1], meta.split()[3], path)
                       for meta, path in zip(out[0::2], out[1::2]) if meta.startswith(b":"))
    scratch = common.scratch()
    try:
        env = common.git_env({"GIT_INDEX_FILE": os.path.join(scratch, "index")})
        for args, given in ((["read-tree", base], None), (["update-index", "-z", "--index-info"], entries)):
            subprocess.run(["git", "-C", clean] + args, input=given, capture_output=True,
                           env=env, check=True, timeout=common.TIMEOUT)
        return subprocess.run(["git", "-C", clean, "write-tree"], capture_output=True, env=env,
                              encoding="utf-8", check=True, timeout=common.TIMEOUT).stdout.strip()
    finally:
        common.remove(scratch)


def handover(clean, base, since, branch, failed, record, out, patterns, allowed_paths,
             secrets, remote, pr_mode, gh_repo=None, max_lines=40):
    """Returns (refusals, what was done)."""
    try:
        tree = rebuild(clean, base, common.git(clean, "rev-parse", "refs/heads/%s^{tree}" % branch))
    except subprocess.CalledProcessError as error:
        return ["its tree cannot be rebuilt file by file: %s"
                % error.stderr.decode("utf-8", "replace").strip()[-200:]], None
    message = ("Fix the %s check failing on main since %s\n\nDrafted by the maintain loop: "
               "the agent's note and the before and after are in the pull request.\n\n"
               "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
               % (", ".join(failed) or "repository", base[:12]))
    sha = subprocess.run(["git", "-C", clean, "commit-tree", tree, "-p", base, "-m", message],
                         capture_output=True, encoding="utf-8", errors="replace",
                         env=common.git_env(BOT), timeout=common.TIMEOUT, check=True).stdout.strip()
    common.git(clean, "update-ref", "refs/heads/" + branch, sha)  # the agent's history is gone

    refusals = []
    diff_paths = changes(clean, base, sha)
    if not diff_paths:
        return ["the fix changes nothing"], None
    for old, new, path in diff_paths:
        if not allowed(path, allowed_paths):
            refusals.append("touches %s, which allowed-paths.txt does not list" % path)
        elif old not in ("000000", "100644") or new not in ("000000", "100644"):
            refusals.append("%s changes from mode %s to %s: only regular files" % (path, old, new))
        elif new != "000000" and common.git(clean, "cat-file", "-t", "%s:%s" % (sha, path)) != "blob":
            refusals.append("%s is not a file" % path)
    lines = sum(int(a) + int(r) if a.isdigit() and r.isdigit() else 1000
                for a, r, _ in (l.split("\t", 2) for l in
                                common.git(clean, "diff", "--numstat", "--no-renames", base, sha).splitlines()))
    if lines > max_lines:
        refusals.append("changes %d lines, more than the %d a bounded fix may" % (lines, max_lines))
    regexes = personal(patterns)
    if not regexes:
        refusals.append("no usable personal pattern in %s: the privacy check cannot run" % patterns)
    if pr_mode == "file" and not os.path.isdir(remote):
        refusals.append("--pr-mode file only pushes to an existing local folder, not %s" % remote)
    if refusals:
        return refusals, None

    refusals = prove(clean, base, sha, since, patterns, record)
    body = draft_text(record, out)
    for where, text in (("the draft", body), ("the diff", common.git(clean, "diff", "--no-renames", base, sha))):
        why = common.secrets_in(text, secrets)
        if why:
            refusals.append("%s holds %s" % (where, why))
        if any(r.search(text) for r in regexes):
            refusals.append("%s matches a personal pattern" % where)
    if refusals:
        return refusals, None

    push_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    push_env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    push = subprocess.run(["git", "-C", clean, "push", "--no-verify", remote,
                           "%s:refs/heads/%s" % (sha, branch)], capture_output=True,
                          encoding="utf-8", errors="replace", env=push_env, timeout=common.TIMEOUT)
    if push.returncode != 0:
        return ["push failed: %s" % push.stderr.strip()], None
    title = message.split("\n", 1)[0]
    body_file = os.path.join(record, "draft-pr.md")
    if pr_mode == "gh":
        open(body_file, "w", encoding="utf-8").write(body)
        pr = subprocess.run(["gh", "pr", "create", "--draft", "--repo", gh_repo, "--base", "main",
                             "--head", branch, "--title", title, "--body-file", body_file],
                            cwd=clean, capture_output=True, encoding="utf-8", errors="replace",
                            timeout=common.TIMEOUT)
        if pr.returncode != 0:
            return ["pushed %s, but the draft was not opened: %s" % (branch, pr.stderr.strip())], None
        return [], "draft pull request %s" % pr.stdout.strip()
    with open(body_file, "w", encoding="utf-8") as handle:
        handle.write("# %s\n\nDraft, base main, head %s (pushed to %s)\n\n%s"
                     % (title, branch, remote, body))
    return [], "draft written to %s, branch pushed to %s" % (body_file, remote)
