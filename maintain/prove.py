#!/usr/bin/env python3
"""Step 5: the before and after, decided by a script and not by the agent's word.

    python3 maintain/prove.py --repo CLONE --base SHA --branch NAME [--since SHA]
                              [--patterns FILE] [--out DIR]

Runs the project's check as it is at --base (copied out, so the branch cannot change the
judge) twice:
  before  at --base, with --commits SINCE..BASE when --since is given: must fail
  after   at the branch tip, with --commits BASE..BRANCH: must pass, every check
Writes before.txt and after.txt to --out. Exit 0 only if both hold.
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402


def prove(repo, base, branch, since=None, patterns=None, out=None):
    scratch = common.scratch()
    try:
        check = common.trusted_check(repo, base, scratch)
        before_args = ["--at", base] + (["--commits", "%s..%s" % (since, base)] if since else [])
        before_code, before = common.run_check(repo, check, before_args, patterns)
        after_code, after = common.run_check(
            repo, check, ["--at", branch, "--commits", "%s..%s" % (base, branch)], patterns)
    finally:
        common.remove(scratch)
    if out:
        os.makedirs(out, exist_ok=True)
        for name, args, code, text in (("before", before_args, before_code, before),
                                       ("after", ["--at", branch, "--commits", "%s..%s" % (base, branch)],
                                        after_code, after)):
            with open(os.path.join(out, name + ".txt"), "w", encoding="utf-8") as handle:
                handle.write("$ python3 scripts/check.py %s   (scripts/ as at %s)\n%s\nexit %d\n"
                             % (" ".join(args), base[:12], text, code))
    problems = []
    if before_code == 0:
        problems.append("the check passes on main: the failure was not reproduced")
    if after_code != 0:
        problems.append("the check fails on the branch: %s" % ", ".join(common.failed_checks(after)))
    if "note: no personal patterns" in after and patterns is not None:
        problems.append("the personal patterns were not read")
    return problems, before, after


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo", required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--since")
    parser.add_argument("--patterns")
    parser.add_argument("--out")
    args = parser.parse_args()
    problems, before, after = prove(args.repo, args.base, args.branch, args.since,
                                    args.patterns, args.out)
    print("before:\n%s\nafter:\n%s" % (before, after))
    for problem in problems:
        print("NOT PROVED: " + problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
