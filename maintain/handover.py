"""Steps 5 and 6: prove the fix, then refuse or push the branch and open a draft.

Called by run.py on a clone it made itself after the agent ended, holding only the
agent's branch, fetched from a bundle. No git command runs in the agent's clone.

Refuses, and pushes nothing, when:
  - the branch is not maintain/..., does not descend from the failing commit, holds a
    merge, or holds more than 3 commits
  - any commit touches a path outside allowed-paths.txt (loaded before the agent
    started), or anything but a regular file with mode 100644, on either side
  - it changes more than max_lines lines
  - no personal pattern is left once comments are dropped: the privacy check would not run
  - the check, copied from the failing commit and run in the sandbox, does not fail on the
    failing commit, or does not pass, privacy included, on the branch (the before and after)
  - the draft, the diff or a commit message holds the agent's token or what looks like
    a credential, or matches a personal pattern
  - pr_mode is "file" and the push URL is not an existing local folder

Never force-pushes, merges, or touches any branch but its own.
"""

import fnmatch
import os
import re
import subprocess

import common

MAX_COMMITS = 3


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


def changes(repo, commit):
    """(old mode, new mode, path) for each path commit changes against its parent."""
    out = subprocess.run(["git", "-C", repo, "diff-tree", "-r", "-z", "--no-renames",
                          "--no-commit-id", "%s^" % commit, commit], capture_output=True,
                         env=common.git_env(), check=True, timeout=common.TIMEOUT).stdout
    fields = out.decode("utf-8", "surrogateescape").split("\0")
    result = []
    for meta, path in zip(fields[0::2], fields[1::2]):
        if meta.startswith(":"):
            old, new = meta[1:].split()[:2]
            result.append((old, new, path))
    return result


def personal(patterns):
    if not patterns or not os.path.isfile(patterns):
        return []
    lines = open(patterns, encoding="utf-8-sig").read().splitlines()
    return [re.compile(l.strip(), re.I) for l in lines if l.strip() and not l.lstrip().startswith("#")]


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


def prove(clean, base, sha, since, patterns, record, allow_host):
    scratch = common.scratch()
    try:
        check = common.trusted_check(clean, base, scratch)
        runs = []
        for name, args in (("before", ["--at", base] + (["--commits", "%s..%s" % (since, base)] if since else [])),
                           ("after", ["--at", sha, "--commits", "%s..%s" % (base, sha)])):
            code, text = common.run_check(clean, check, args, patterns, allow_host)
            with open(os.path.join(record, name + ".txt"), "w", encoding="utf-8") as handle:
                handle.write("$ python3 scripts/check.py %s   (scripts/ as at %s, in the sandbox)\n%s\nexit %d\n"
                             % (" ".join(args), base[:12], text, code))
            runs.append((code, text))
    finally:
        common.remove(scratch)
    (before_code, before), (after_code, after) = runs
    problems = []
    if before_code in (0, 125):
        problems.append("the failure was not reproduced on the failing commit%s"
                        % (": " + before if before_code == 125 else ""))
    if after_code != 0 or "ok   private" not in after or "note: no personal patterns" in after:
        problems.append("the check does not pass on the branch, privacy included: %s"
                        % (", ".join(common.failed_checks(after)) or after.strip()[-200:]))
    return problems


def handover(clean, base, since, branch, record, out, patterns, allowed_paths, secrets,
             push_url, pr_mode, gh_repo=None, max_lines=40, allow_host=False):
    """Returns (refusals, what was done)."""
    if not branch.startswith("maintain/"):
        return ["the branch %s is not maintain/..." % branch], None
    sha = common.git(clean, "rev-parse", "--verify", "-q", "refs/heads/" + branch, check=False)
    if not sha:
        return ["no branch %s came back from the agent" % branch], None
    if subprocess.run(["git", "-C", clean, "merge-base", "--is-ancestor", base, sha],
                      env=common.git_env(), timeout=common.TIMEOUT).returncode != 0:
        return ["%s does not descend from the failing commit" % branch], None
    commits = common.git(clean, "rev-list", "--reverse", "%s..%s" % (base, sha)).split()
    refusals = []
    if not commits:
        return ["%s adds no commit" % branch], None
    if len(commits) > MAX_COMMITS:
        refusals.append("%d commits, more than %d" % (len(commits), MAX_COMMITS))
    if common.git(clean, "rev-list", "--min-parents=2", "%s..%s" % (base, sha)):
        refusals.append("it holds a merge commit")
    for commit in commits:
        for old, new, path in changes(clean, commit):
            if not allowed(path, allowed_paths):
                refusals.append("touches %s, which allowed-paths.txt does not list" % path)
            elif old not in ("000000", "100644") or new not in ("000000", "100644"):
                refusals.append("%s changes from mode %s to %s: only regular files" % (path, old, new))
    lines = sum(int(a) + int(r) if a.isdigit() and r.isdigit() else 1000
                for a, r, _ in (l.split("\t", 2) for l in
                                common.git(clean, "diff", "--numstat", base, sha).splitlines()))
    if lines > max_lines:
        refusals.append("changes %d lines, more than the %d a bounded fix may" % (lines, max_lines))
    regexes = personal(patterns)
    if not regexes:
        refusals.append("no personal pattern in %s once comments are dropped: the privacy "
                        "check cannot run, so nothing is pushed" % patterns)
    if pr_mode == "file" and not common.is_local_path(push_url):
        refusals.append("--pr-mode file only pushes to an existing local folder, not %s" % push_url)
    if pr_mode == "gh" and not gh_repo:
        refusals.append("--pr-mode gh needs --gh-repo")
    if refusals:
        return refusals, None

    refusals = prove(clean, base, sha, since, patterns, record, allow_host)
    body = draft_text(record, out)
    published = {
        "the draft": body,
        "the diff": common.git(clean, "diff", base, sha),
        "the commit messages": common.git(clean, "log", "--format=%B", "%s..%s" % (base, sha)),
    }
    for where, text in published.items():
        why = common.secrets_in(text, secrets)
        if why:
            refusals.append("%s holds %s" % (where, why))
        if any(r.search(text) for r in regexes):
            refusals.append("%s matches a personal pattern" % where)
    if refusals:
        return refusals, None

    push_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    push_env.update(GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    push = subprocess.run(["git", "-C", clean, "push", "--no-verify", push_url,
                           "%s:refs/heads/%s" % (sha, branch)],
                          capture_output=True, text=True, env=push_env, timeout=common.TIMEOUT)
    if push.returncode != 0:
        return ["push failed: %s" % push.stderr.strip()], None
    title = common.git(clean, "log", "-1", "--format=%s", sha).replace("@", "")[:100]
    body_file = os.path.join(record, "draft-pr.md")
    if pr_mode == "gh":
        open(body_file, "w", encoding="utf-8").write(body)
        pr = subprocess.run(["gh", "pr", "create", "--draft", "--repo", gh_repo, "--base", "main",
                             "--head", branch, "--title", title, "--body-file", body_file],
                            capture_output=True, text=True, timeout=common.TIMEOUT)
        if pr.returncode != 0:
            return ["pushed, but the draft was not opened: %s" % pr.stderr.strip()], None
        return [], "draft pull request %s" % pr.stdout.strip()
    with open(body_file, "w", encoding="utf-8") as handle:
        handle.write("# %s\n\nDraft, base main, head %s (pushed to %s)\n\n%s"
                     % (title, branch, push_url, body))
    return [], "draft written to %s, branch pushed to %s" % (body_file, push_url)
