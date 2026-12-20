#!/usr/bin/env python3
"""Step 6: refuse, or push the branch and open a draft.

    python3 maintain/handover.py --repo CLONE --base SHA --branch maintain/NAME
        --record DIR --patterns FILE --push-url URL (--pr-mode file | --pr-mode gh --gh-repo R)

Refuses, and pushes nothing, when:
  - the branch is not maintain/..., or adds no commit over --base
  - any commit on it touches a path in protected-paths.txt (read from this folder,
    never from the branch)
  - it changes more than --max-lines lines (a bounded fix is small)
  - the personal patterns file is missing or empty: the privacy check would not run
  - the project's check, as it is at --base, fails at the branch tip with
    --commits BASE..BRANCH (this is the privacy check before any push, and the rest)
  - the draft's text matches a personal pattern
  - --pr-mode file and --push-url is not a local path (the dry-run never reaches a
    real remote)

Never force-pushes, merges, or touches any branch but its own. --pr-mode gh opens a
draft pull request with gh; --pr-mode file writes it to RECORD/draft-pr.md instead.
"""

import argparse
import fnmatch
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402


def load_protected(path=common.PROTECTED_FILE):
    with open(path, encoding="utf-8") as handle:
        return [l.strip() for l in handle if l.strip() and not l.lstrip().startswith("#")]


def protected_match(path, patterns):
    for pattern in patterns:
        if pattern.endswith("/"):
            if path.startswith(pattern):
                return pattern
        elif "/" in pattern:
            if fnmatch.fnmatchcase(path, pattern):
                return pattern
        elif any(fnmatch.fnmatchcase(part, pattern) for part in path.split("/")):
            return pattern
    return None


def touched_paths(repo, base, branch):
    """Every path any commit in base..branch touches, merges included."""
    out = subprocess.run(["git", "-C", repo, "log", "--format=", "--name-only", "-z", "-m",
                          "--no-renames", "%s..%s" % (base, branch)],
                         capture_output=True, env=common.git_env(), check=True).stdout
    return sorted({p.strip("\n") for p in out.decode("utf-8", "surrogateescape").split("\0")
                   if p.strip("\n")})


def changed_lines(repo, base, branch):
    total = 0
    for line in common.git(repo, "diff", "--numstat", base, branch).splitlines():
        added, removed, _ = line.split("\t", 2)
        total += int(added) if added.isdigit() else 1000
        total += int(removed) if removed.isdigit() else 1000
    return total


def read(path):
    return open(path, encoding="utf-8").read() if os.path.exists(path) else ""


def draft_text(record, branch):
    note = read(os.path.join(record, "note.md")).strip() or "(no note)"
    parts = [
        "Draft opened by the maintain loop (maintain/ in this repository). Nobody has "
        "integrated it: it waits for the user.",
        "",
        "## What the agent says it did",
        "",
        note,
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
    ]
    return "\n".join(parts) + "\n"


def handover(repo, base, branch, record, patterns, push_url, pr_mode, gh_repo=None,
             max_lines=40, protected_file=common.PROTECTED_FILE):
    """Returns (refusals, what was done)."""
    if not branch.startswith("maintain/"):
        return ["the branch %s is not maintain/..." % branch], None
    if not common.git(repo, "rev-list", "%s..%s" % (base, branch), check=False):
        return ["%s adds no commit over %s" % (branch, base[:12])], None

    refusals = []
    protected = load_protected(protected_file)
    for path in touched_paths(repo, base, branch):
        hit = protected_match(path, protected)
        if hit:
            refusals.append("touches %s, protected by '%s' in protected-paths.txt" % (path, hit))
    lines = changed_lines(repo, base, branch)
    if lines > max_lines:
        refusals.append("changes %d lines, more than the %d a bounded fix may" % (lines, max_lines))

    regexes = []
    if not patterns or not os.path.isfile(patterns) or not read(patterns).strip():
        refusals.append("no personal patterns at %s: the privacy check cannot run, so "
                        "nothing is pushed" % patterns)
    else:
        regexes = [re.compile(l.strip(), re.I) for l in read(patterns).splitlines()
                   if l.strip() and not l.lstrip().startswith("#")]
        scratch = common.scratch()
        try:
            check = common.trusted_check(repo, base, scratch)
            code, output = common.run_check(
                repo, check, ["--at", branch, "--commits", "%s..%s" % (base, branch)], patterns)
        finally:
            common.remove(scratch)
        with open(os.path.join(record, "handover-check.txt"), "w", encoding="utf-8") as handle:
            handle.write(output)
        if code != 0 or "ok   private" not in output:
            refusals.append("the check (privacy included) fails on the branch: %s"
                            % ", ".join(common.failed_checks(output)))

    if pr_mode == "file" and not common.is_local_path(push_url):
        refusals.append("--pr-mode file only pushes to a local path, not %s" % push_url)
    if pr_mode == "gh" and not gh_repo:
        refusals.append("--pr-mode gh needs --gh-repo")

    body = draft_text(record, branch)
    if any(r.search(body) for r in regexes):
        refusals.append("the draft's text matches a personal pattern")
    if refusals:
        return refusals, None

    push = subprocess.run(["git", "-C", repo, "push", "--no-verify", push_url,
                           "%s:refs/heads/%s" % (branch, branch)],
                          capture_output=True, text=True, env=common.git_env())
    if push.returncode != 0:
        return ["push failed: %s" % push.stderr.strip()], None
    title = common.git(repo, "log", "-1", "--format=%s", branch)
    if pr_mode == "gh":
        body_file = os.path.join(record, "draft-pr-body.md")
        open(body_file, "w", encoding="utf-8").write(body)
        pr = subprocess.run(["gh", "pr", "create", "--draft", "--repo", gh_repo, "--base", "main",
                             "--head", branch, "--title", title, "--body-file", body_file],
                            capture_output=True, text=True)
        if pr.returncode != 0:
            return ["pushed, but the draft was not opened: %s" % pr.stderr.strip()], None
        return [], "draft pull request %s" % pr.stdout.strip()
    with open(os.path.join(record, "draft-pr.md"), "w", encoding="utf-8") as handle:
        handle.write("# %s\n\nDraft, base main, head %s (pushed to %s)\n\n%s"
                     % (title, branch, push_url, body))
    return [], "draft written to %s, branch pushed to %s" % (
        os.path.join(record, "draft-pr.md"), push_url)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--record", required=True)
    parser.add_argument("--patterns")
    parser.add_argument("--push-url", required=True)
    parser.add_argument("--pr-mode", choices=["file", "gh"], required=True)
    parser.add_argument("--gh-repo")
    parser.add_argument("--max-lines", type=int, default=40)
    args = parser.parse_args()
    refusals, done = handover(args.repo, args.base, args.branch, args.record, args.patterns,
                              args.push_url, args.pr_mode, args.gh_repo, args.max_lines)
    for refusal in refusals:
        print("REFUSED: " + refusal)
    if done:
        print(done)
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main())
