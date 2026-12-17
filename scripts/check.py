#!/usr/bin/env python3
"""Check this repository: what AGENTS.md asks that a script can decide.

    python3 scripts/check.py                 the staged files (what a commit would hold)
    python3 scripts/check.py --at REV        the files of commit REV, to audit the past
    python3 scripts/check.py --commits A..B  also what each commit in A..B adds

Checks:
  links     every relative link in Markdown resolves, anchors included
  names     workflow/ names none of the words in scripts/workflow-names.txt
  tasks     every task file has a valid Status and the sections the format requires
  private   no file under private/ and no CLAUDE.local.md is in the files checked or
            added, and nothing added matches a personal pattern

The personal patterns are never in the repository: one regular expression per line, in
the file $REPO_CHECK_PERSONAL names, or else .git/info/personal-patterns. Case is ignored;
a pattern that must keep it is written (?-i:...). Without a list at the default place the
personal patterns are not checked, and the output says so. The output never shows a
pattern or the text it matched, and any file name that matches one is printed as
<file matching pattern N>: CI logs can be public.

What is added: the staged change, or each commit of --commits. A merge adds only what is
new against every parent, so merging a branch does not repeat what it already had.

Only the Python standard library. Exit status 1 if any check fails.
"""

import argparse
import os
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES_FILE = os.path.join(HERE, "workflow-names.txt")
STATUSES = ["proposed", "shaping", "building", "checking", "waiting for user", "done", "stopped"]
SECTIONS = ["Intent", "Done when", "Plan", "Decisions", "Evidence"]
TASK_NAME = re.compile(r"^\d{3}-[a-z0-9-]+\.md$")


def git(*args, data=None):
    result = subprocess.run(["git", "--literal-pathspecs", *args], input=data,
                            capture_output=True, check=False)
    if result.returncode != 0:
        sys.exit("git %s failed: %s" % (" ".join(args), result.stderr.decode().strip()))
    return result.stdout


def zsplit(output):
    return [p for p in output.decode("utf-8", "surrogateescape").split("\0") if p]


# ---------------------------------------------------------------- reading files

class Tree:
    """The files of the index (rev None) or of a commit."""

    def __init__(self, rev):
        self.blobs = {}
        if rev is None:
            for entry in zsplit(git("ls-files", "-s", "-z")):
                meta, path = entry.split("\t", 1)
                self.blobs[path] = meta.split()[1]
        else:
            for entry in zsplit(git("ls-tree", "-r", "-z", rev)):
                meta, path = entry.split("\t", 1)
                if meta.split()[1] == "blob":
                    self.blobs[path] = meta.split()[2]
        self.paths = set(self.blobs)
        self.dirs = {""}
        for path in self.paths:
            d = os.path.dirname(path)
            while d and d not in self.dirs:
                self.dirs.add(d)
                d = os.path.dirname(d)
        self._texts = {}

    def text(self, path):
        blob = self.blobs[path]
        if blob not in self._texts:
            data = git("cat-file", "blob", blob)
            self._texts[blob] = data.decode("utf-8", "replace").replace("\r\n", "\n")
        return self._texts[blob]


# ---------------------------------------------------------------- Markdown

FENCE_OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
FENCE_CLOSE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")
SETEXT = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
HTML_ANCHOR = re.compile(r"<a\s[^>]*\b(?:id|name)\s*=\s*[\"']([^\"']+)[\"']", re.IGNORECASE)
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
# [text](target "title"): text may wrap but not cross a blank line; the target may be
# <in angle brackets> or have one level of parentheses.
INLINE_LINK = re.compile(
    r"!?\[(?:[^\[\]\n]|\n(?![ \t]*\n)|\[[^\[\]\n]*\])*\]"
    r"\(\s*(<[^>\n]*>|(?:[^\s()<]|\([^\s()]*\))+)"
    r"(?:\s+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^()\n]*\)))?\s*\)")
REF_DEF = re.compile(r"^ {0,3}\[(?!\^)[^\]\n]+\]:[ \t]*(<[^>\n]*>|\S+)", re.MULTILINE)


def prose_lines(text, blank_code=True):
    """Each line, with fenced code blocks emptied and, if asked, code spans blanked.

    A fence closes only with the same character, at least as long, and nothing after it.
    """
    lines, fence = [], None
    for line in text.split("\n"):
        if fence:
            close = FENCE_CLOSE.match(line)
            if close and close.group(1)[0] == fence[0] and len(close.group(1)) >= len(fence):
                fence = None
            lines.append("")
            continue
        match = FENCE_OPEN.match(line)
        if match and not (match.group(1)[0] == "`" and "`" in match.group(2)):
            fence = match.group(1)
            lines.append("")
            continue
        lines.append(CODE_SPAN.sub(lambda m: " " * len(m.group(0)), line)
                     if blank_code else line)
    return lines


def slug(heading):
    """The anchor GitHub gives a heading."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # links keep their text
    text = re.sub(r"<[^>]+>", "", text).replace("`", "").lower()
    text = re.sub(r"(?<!\w)_+|_+(?!\w)", "", text)  # _emphasis_, not snake_case
    text = "".join(c for c in text if c in " -_" or unicodedata.category(c)[0] in "LNM")
    return text.replace(" ", "-")


def anchors(text):
    seen, result, previous = {}, set(), ""
    for line in prose_lines(text, blank_code=False):
        result.update(HTML_ANCHOR.findall(line))
        heading = None
        match = HEADING.match(line)
        if match:
            heading = match.group(1) or ""
        elif SETEXT.match(line) and previous.strip() and not HEADING.match(previous):
            heading = previous.strip()
        previous = "" if match else line
        if heading is None:
            continue
        base = slug(heading)
        count = seen.get(base, 0)
        seen[base] = count + 1
        result.add(base if count == 0 else "%s-%d" % (base, count))
    return result


def links(text):
    """(line number, target) of every link outside code."""
    prose = "\n".join(prose_lines(text))
    found = [(m.start(1), m.group(1)) for m in INLINE_LINK.finditer(prose)]
    found += [(m.start(1), m.group(1)) for m in REF_DEF.finditer(prose)]
    for position, target in sorted(found):
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        yield prose.count("\n", 0, position) + 1, target


# ---------------------------------------------------------------- checks

def check_links(tree):
    problems, known = [], {}
    for path in sorted(p for p in tree.paths if p.endswith(".md")):
        for number, target in links(tree.text(path)):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue  # a URL, not a file in the repository
            file_part, _, anchor = target.partition("#")
            file_part = unquote(file_part.split("?")[0])
            where = "%s:%d: link '%s'" % (path, number, target)
            if file_part:
                if file_part.startswith("/"):
                    resolved = os.path.normpath(file_part.lstrip("/") or ".")
                else:
                    resolved = os.path.normpath(os.path.join(os.path.dirname(path), file_part))
                resolved = "" if resolved == "." else resolved
                if resolved == ".." or resolved.startswith("../"):
                    problems.append("%s leaves the repository. Link to a file in it, "
                                    "or use a full URL." % where)
                    continue
                if resolved not in tree.paths and resolved not in tree.dirs:
                    problems.append("%s: %s does not exist. Fix the path, relative to "
                                    "%s." % (where, resolved, os.path.dirname(path) or "the root"))
                    continue
            else:
                resolved = path
            if anchor and resolved.endswith(".md") and resolved in tree.paths:
                if resolved not in known:
                    known[resolved] = anchors(tree.text(resolved))
                if unquote(anchor) not in known[resolved]:
                    problems.append("%s: %s has no heading with anchor #%s. Use the "
                                    "heading's anchor: lowercase, spaces as hyphens, "
                                    "punctuation removed." % (where, resolved, anchor))
    return problems


def load_list(path):
    with open(path, encoding="utf-8-sig") as handle:
        return [line.strip() for line in handle
                if line.strip() and not line.lstrip().startswith("#")]


def check_names(tree):
    names = load_list(NAMES_FILE)
    pattern = re.compile(r"(?<![A-Za-z0-9])(%s)(?![A-Za-z])"
                         % "|".join(re.escape(n) for n in names), re.IGNORECASE)
    problems = []
    for path in sorted(p for p in tree.paths if p.startswith("workflow/")):
        for number, line in enumerate(tree.text(path).split("\n"), 1):
            for match in pattern.finditer(line):
                problems.append(
                    "%s:%d: names '%s'. workflow/ is generic: describe the need, not the "
                    "provider, tool, model or repository (list in scripts/workflow-names.txt)."
                    % (path, number, match.group(1)))
    return problems


def check_tasks(tree):
    problems = []
    for path in sorted(p for p in tree.paths
                       if os.path.dirname(p) == "tasks" and p.endswith(".md")):
        if not TASK_NAME.match(os.path.basename(path)):
            problems.append("%s: task files are named tasks/NNN-short-name.md." % path)
            continue
        lines = prose_lines(tree.text(path), blank_code=False)
        status = [l for l in lines if l.startswith("Status:")]
        if not lines[0].startswith("# "):
            problems.append("%s:1: the first line is the title, '# Title'." % path)
        if not status:
            problems.append("%s: no 'Status:' line. Add one after the title." % path)
        elif status[0][len("Status:"):].strip() not in STATUSES:
            problems.append("%s: Status '%s' is not one of: %s." % (
                path, status[0][len("Status:"):].strip(), " | ".join(STATUSES)))
        found = [l[3:].strip() for l in lines if l.startswith("## ")]
        missing = [s for s in SECTIONS if s not in found]
        if missing:
            problems.append("%s: missing section(s) %s. A task file has, in order: %s." % (
                path, ", ".join("'## %s'" % s for s in missing), ", ".join(SECTIONS)))
        elif [s for s in found if s in SECTIONS] != SECTIONS:
            problems.append("%s: sections out of order. A task file has, in order: %s." % (
                path, ", ".join(SECTIONS)))
    return problems


def personal_patterns():
    path = os.environ.get("REPO_CHECK_PERSONAL")
    if path and not os.path.isfile(path):
        print("REPO_CHECK_PERSONAL names %s, which is not a file." % path)
        sys.exit(2)
    if not path:
        common = git("rev-parse", "--git-common-dir").decode().strip()
        path = os.path.join(common, "info", "personal-patterns")
    if not os.path.isfile(path):
        return None, path
    patterns = []
    for number, text in enumerate(load_list(path), 1):
        try:
            patterns.append(re.compile(text, re.IGNORECASE))
        except re.error:
            # Nothing about the pattern itself: it would reach the log.
            print("personal pattern number %d in %s is invalid." % (number, path))
            sys.exit(2)
    return patterns, path


def is_private(path):
    return (path == "private" or path.startswith("private/")
            or os.path.basename(path) == "CLAUDE.local.md")


def empty_tree():
    return git("hash-object", "-t", "tree", "-w", "--stdin", data=b"").decode().strip()


def diff_args(parent, rev):
    return [parent] if rev is None else [parent, rev]


def added_lines(parent, rev, path):
    """The texts of the lines added to one file, as a list of (line number, text)."""
    cached = ["--cached"] if rev is None else []
    out = git("diff", *cached, "--text", "--no-textconv", "--no-ext-diff", "--no-color",
              "-U0", "--no-renames", *diff_args(parent, rev), "--", path)
    result, number, in_hunk = [], 0, False
    for line in out.decode("utf-8", "replace").split("\n"):
        if line.startswith("@@"):
            in_hunk = True
            number = int(re.search(r"\+(\d+)", line).group(1))
        elif in_hunk and line.startswith("+"):
            result.append((number, line[1:].rstrip("\r")))
            number += 1
    return result


def new_content(parents, rev):
    """What rev (None: the index) adds against every one of its parents.

    Paths come from -z name lists, never from patch text. Lines count as added only if
    they are added against every parent, as in a merge's own changes.
    """
    cached = ["--cached"] if rev is None else []
    path_sets = [set(zsplit(git("diff", *cached, "--name-only", "-z", "--no-renames",
                                "--diff-filter=AMT", *diff_args(p, rev))))
                 for p in parents]
    paths = set.intersection(*path_sets)
    lines = {}
    for path in sorted(paths):
        per_parent = [added_lines(p, rev, path) for p in parents]
        others = [{text for _, text in added} for added in per_parent[1:]]
        lines[path] = [(n, t) for n, t in per_parent[0] if all(t in o for o in others)]
    return paths, lines


def parents_of(rev):
    ids = git("rev-list", "--max-count=1", "--parents", rev).decode().split()
    return ids[1:] or [empty_tree()]


def check_private(tree, changes, patterns):
    problems = []
    for path in sorted(p for p in tree.paths if is_private(p)):
        problems.append("%s is in the files checked. Files under private/ and "
                        "CLAUDE.local.md are never committed: git rm --cached -- '%s'."
                        % (path, path))
    for label, fix, message, (paths, lines) in changes:
        for path in sorted(paths):
            if is_private(path) and path not in tree.paths:
                problems.append("%s: %s adds it, and private files are never committed. %s"
                                % (path, label, fix))
        for i, pattern in enumerate(patterns or [], 1):
            # The pattern, the text and the file name stay out of the output.
            if any(pattern.search(path) for path in paths):
                problems.append("%s adds a file whose name matches personal pattern "
                                "number %d. %s" % (label, i, fix))
            if message is not None and pattern.search(message):
                problems.append("%s: its message matches personal pattern number %d. %s"
                                % (label, i, fix))
            for path, added in sorted(lines.items()):
                for number, text in added:
                    if pattern.search(text):
                        problems.append("%s:%d: %s adds text that matches personal pattern "
                                        "number %d. %s" % (path, number, label, i, fix))
    return problems


def redact(line, patterns, paths):
    """The line with every file name, or other word, that matches a pattern hidden."""
    for i, pattern in enumerate(patterns or [], 1):
        for path in sorted((p for p in paths if pattern.search(p)), key=len, reverse=True):
            line = line.replace(path, "<file matching pattern %d>" % i)
        spans = []
        for match in pattern.finditer(line):
            start, end = match.start(), match.end()
            while start > 0 and line[start - 1] not in " '\t":
                start -= 1
            while end < len(line) and line[end] not in " '\t":
                end += 1
            if spans and start <= spans[-1][1]:
                start = spans.pop()[0]  # the same word, matched twice
            spans.append((start, end))
        for start, end in reversed(spans):
            line = line[:start] + "<text matching pattern %d>" % i + line[end:]
    return line


# ---------------------------------------------------------------- main

REWRITE = ("Rewrite that commit so it never adds it, for example by squashing the branch, "
           "before pushing.")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--at", metavar="REV", help="check the files of this commit")
    parser.add_argument("--commits", metavar="A..B",
                        help="also check what each commit in this range adds")
    args = parser.parse_args()

    os.chdir(git("rev-parse", "--show-toplevel").decode().strip())
    tree = Tree(args.at)
    patterns, patterns_path = personal_patterns()

    def commit_change(commit):
        message = git("log", "-1", "--format=%B", commit).decode("utf-8", "replace")
        return ("commit %s" % commit[:12], REWRITE, message,
                new_content(parents_of(commit), commit))

    if args.at:
        changes = [commit_change(args.at)]
    else:
        head = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"],
                              capture_output=True).stdout.decode().strip()
        parents = [head or empty_tree()]
        merge_head = git("rev-parse", "--git-path", "MERGE_HEAD").decode().strip()
        if os.path.isfile(merge_head):
            with open(merge_head) as handle:
                parents += handle.read().split()
        changes = [("the staged change", "Unstage it and remove it.", None,
                    new_content(parents, None))]
    if args.commits:
        for commit in git("rev-list", "--reverse", args.commits).decode().split():
            changes.append(commit_change(commit))

    results = {
        "links": check_links(tree),
        "names": check_names(tree),
        "tasks": check_tasks(tree),
        "private": check_private(tree, changes, patterns),
    }
    paths = set(tree.paths).union(*(change[3][0] for change in changes))
    failed = False
    for name, problems in results.items():
        failed = failed or bool(problems)
        print("%s %s" % ("FAIL" if problems else "ok  ", name))
        for problem in problems:
            print("  " + redact(problem, patterns, paths))
    if patterns is None:
        print("note: no personal patterns in %s, so they were not checked. "
              "Set REPO_CHECK_PERSONAL to a file outside the repository." % patterns_path)
    print("Checked %s." % ("commit %s" % args.at if args.at else "the staged files"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
