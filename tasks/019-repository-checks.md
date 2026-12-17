# Check this repository with a command, not with prose

Status: done

## Intent

The workflow is built with itself, and the principle studied in task 013
(lessons in structure) says guarantees belong in automated checks before
written rules. This repository's own checks are written rules in
[AGENTS.md](../AGENTS.md): links resolve, documents do not contradict each other,
`workflow/` names no repository, provider or tool, nothing from `private/` or personal data
is committed. Only `private/` has a structural guard (`.gitignore`). Reviews read for the
rest by hand.

## Done when

- One command runs, and fails with a message that says how to fix it:
  - every relative link in Markdown resolves, anchors included;
  - `workflow/` contains none of a list of provider, tool and model names, and not this
    repository's name (the list is a file, easy to extend);
  - every task file has a valid Status and the sections the format requires;
  - no file under `private/`, no `CLAUDE.local.md`, and none of a list of personal patterns
    kept outside the repository, is staged or committed.
- Each check is shown to fail on a real past mistake from the history, or on a planted one
  if there is none, and passes on `main`.
- It runs in a local hook that each checkout can install, and in CI on pull requests.
- `AGENTS.md`'s Checks line points to the command; what stays prose is only what needs
  judgment (documents not contradicting each other, an agent being able to follow).
- It names no personal data or account. Nothing in `workflow/` changes.

## Plan

1. A small script per check, or one script, in the language that needs no installation
   (shell, or what the machine already has).
2. Find past mistakes in the history to prove each check (broken links in reviews,
   for example).
3. CI on pull requests; an install line for the local hook.
4. Pull request. It does not touch `workflow/`, so it can be merged at this repository's
   autonomy level.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building. (User, 2026-12-17)
- Arrangement: built by Claude Opus 5.5 in its own worktree; reviewed by Claude Sonnet 5.5
  on the other account before the pull request, since it adds CI and a hook. (Agent)
- One script, `scripts/check.py`, in Python with only its standard library: the hook and
  CI machines already have it, and anchors and task sections are clumsy in shell. The
  names list is `scripts/workflow-names.txt`. (Agent)
- It checks what a commit would hold, the staged files, not the working copy, so the hook
  judges exactly what is committed. `--at REV` checks a past commit: kept, though the
  review suggested dropping it, because it is how the proofs below run against the
  history, and it is a few lines. (Agent)
- The private check fails on a private file anywhere in the files checked, and on a match
  of a personal pattern in what is added (the staged change, and each commit of a pull
  request with `--commits`: its files, file names and message), not in everything already
  committed, which should not block every unrelated commit. A merge adds only what is new against
  every parent. `--commits` over the whole history audits the rest. (Agent)
- Personal patterns are regular expressions in a file outside the repository:
  `$REPO_CHECK_PERSONAL`, or `.git/info/personal-patterns`, shared by every worktree of
  the clone. In CI, an optional `PERSONAL_PATTERNS` secret. Output gives the file, line and
  pattern number, never the pattern or the text, since CI logs are public; a file name that
  matches one is printed as `<file matching pattern N>`. Without a list the check says it
  did not run that part; a `$REPO_CHECK_PERSONAL` naming no file is an error. Case is
  ignored, since names, emails and domains are written in any case; a pattern that must
  keep it is written `(?-i:...)`. (Agent)
- The hook is a copy of `scripts/pre-commit` in the clone's hooks folder, not
  `core.hooksPath`: that setting would silently turn off the hooks a clone already has.
  The copy only calls the checkout's own `scripts/check.py`, and does nothing on branches
  that do not have it. (Agent)
- The draft linked to task 013, which is not on `main` yet: the link check refused it (see
  Evidence), so this file names task 013 without a link. (Agent)
- Review findings: all must-fix and should-fix applied, and the nits: anchors
  case-sensitive, setext headings and `<a id>`, commit messages matched, redundant names
  dropped, no credentials kept in CI. (Agent, 2026-12-17)
- CI also runs on each push to `main`, over the pushed commits. It detects there, after
  the fact, what a pull request cannot show: the squash or merge commit GitHub writes from
  the pull request's title and body, the merged result if `main` moved after the last run,
  and direct pushes. It does not prevent them. (Agent, from the second review)
- Second review: all applied. The task only needs integrating, so it is done. (Agent,
  2026-12-17)

## Evidence

**The command,** 2026-12-17, on this branch rebased onto `main`: `python3 scripts/check.py`
passes links, names, tasks and private, with a personal pattern list in place. Every commit
in the repository's history, 216 counting the tools' checkpoint refs, passes links, names
and tasks with `--at`; `--commits main..HEAD` passes too.

Each check against a mistake. One is real, from this task's own draft; the others were
planted in a throwaway clone with the hook installed, and each commit was refused:

| Check | Mistake | Source | Result |
|---|---|---|---|
| links | This task's draft links to `013-lessons-in-structure.md`, not on `main` | Real, the draft as written | `FAIL links`, file and line, path that does not exist |
| links | An anchor to a heading that does not exist | Planted | Refused; correct anchors, duplicates (`-1`) and links in code pass |
| names | A provider and a tool named in `workflow/WORKFLOW.md` | Planted: none in `workflow/`'s history | Refused, each name with its line |
| names | This repository's URL in `workflow/` | Planted | Refused for the host and the repository's name |
| tasks | Status `finished`; `## Evidence` renamed; two sections swapped | Planted: every past task file is valid | Refused, with the valid statuses or sections |
| private | A file under `private/`, force-added; `CLAUDE.local.md`, force-added | Planted: never committed | Refused, with the `git rm --cached` line |
| private | Text matching a made-up personal pattern, committed to a task file | Planted, with `--at` and a pattern list outside the repository | Each line refused, by pattern number only |
| private | A pull request whose first commit adds `private/` and whose second removes it | Planted, `--commits` as CI runs it | Refused: the first commit is named |

**Anchors match GitHub's.** For the 20 Markdown files on `main`, the anchors the script
computes equal the `id`s GitHub gives on the rendered pages, with no difference.

**The hook,** in a throwaway clone: installed with the line in `scripts/pre-commit`, it
refused a commit in a linked worktree on this branch, and let one through on a worktree of
an older commit, which has no check. A second install leaves the existing hook alone.

**CI** parses as YAML and runs the same command with `--commits base..head`; the range mode
was tested locally, above and below.

**Review,** 2026-12-17. A Claude Sonnet 5.5 agent that did not build it reviewed the first
version: not ready. Each finding, with its cases run again in a throwaway clone, 34 of 34
as expected, with a made-up pattern:

| Finding | What was wrong | Done | Cases, now |
|---|---|---|---|
| M1 | Private files passed when binary, empty, with a path Git quotes, after a path with spaces, or with `diff.noprefix` | Paths from `-z` lists, never from patch text; any private file in the files checked fails | All five refused |
| M2 | Merge commits were skipped in CI | Merges included; only what is new against every parent counts | A merge adding a private file and a match is refused |
| S1 | Merging `main` was refused for a match `main` already had | The staged merge uses the same every-parent rule | Passes; a match added in the resolution is refused; a pull request that merged `main` passes `--commits` as CI runs it |
| S2 | Matches missed after `++ `, after `\r`, with a NUL byte, in a file name | `--text --no-textconv`, split on `\n`, headers only before the first hunk, file names matched and not printed | All four refused |
| S3 | The install line overwrote a hook | It says the hook exists and leaves it | Second install refused |
| S4 | An invalid pattern printed a traceback quoting it | Only its number, exit 2 | As described |
| S5 | Several links missed or wrongly refused | Fences closed only by the same character, as long, with nothing after; links over joined lines; `<...>` and one level of parentheses; footnotes skipped; `.`, `..` and a leading `/` resolved | Three refused, five pass |
| S6 | `GPT-5`, `gpt-4o`, `Claude-based`, `GitHub-hosted` passed | A name counts unless a letter or digit is next to it | All refused |
| S7 | Evidence files beside the tasks refused; code blocks counted | Only `.md` files directly in `tasks/`, prose lines only | As described |
| S8 | `git rm --cached` cannot fix a past commit | For a commit, it says to rewrite it before pushing | As described |

**Second review,** 2026-12-17, by another Claude Sonnet 5.5 agent: not ready, three must-fix.
This file and the commit say only what the check does; the case script that could delete
files when run without arguments is not committed; file names that match a personal
pattern are redacted where the output is printed, and so is any other word that matches.
Patterns now ignore case: with case kept, `zyxcorp.example`, `ZYXCORP` and
`QWO@Example.invalid` passed. Names count with a digit after them (`GPT4`), `VSCode` is in
the list, CRLF files are read as lines, the pattern file may start with a BOM, and the push
trigger above was added. All the cases of both reviews run again in a throwaway clone with
made-up patterns: 44 of 44 as expected.

Limits of the hook: a clean `git merge` does not run pre-commit, a clone with
`core.hooksPath` set ignores the copy, and commit messages are checked only in CI.

Not verified: CI on GitHub, which runs only once the pull request is open or `main` is
pushed, and the `PERSONAL_PATTERNS` secret, which is not set. Before integrating, a pull
request's checks do not see the squash or merge commit GitHub writes from its title and
body, the merged result if `main` moves after the last run, or a direct push to `main`; the
run on `main` reports them afterwards. No cost limit was given and no paid trial was run.
