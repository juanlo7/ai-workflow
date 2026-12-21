# Give the workflow a version and a changelog

Status: checking

## Intent

Projects copy `WORKFLOW.md` and update it only when the user asks their agent to. Today the
agent finds out what changed by comparing the two files: it cannot tell which version a
project has, whether a change breaks something, or whether the project's own file needs a
new line. The user wants a version number and a changelog so that updating says this
plainly.

Only that. Checking for new versions or updating without the user asking stays an open
question in [goals.md](../docs/goals.md).

## Done when

- `WORKFLOW.md` says its version in one line.
- A changelog lists each version: what changed, whether a project must change its own
  file, and what to do about it. It also covers changes to the setup message and
  [local-files.md](../docs/local-files.md), which projects already set up do not receive.
- The README's update instructions use them: the agent reads the project's version, the
  entries since then, and reports what the project needs.
- An agent with no previous context, updating a test project from an older version,
  reports what changed and what its settings need from the changelog alone.
- `WORKFLOW.md` still names neither this repository nor a tool. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request, since it changes `workflow/` and the README's update instructions.
- The user approves the merge: it publishes to every project.

## Plan

- `WORKFLOW.md` gets one line, `Version: 1`, under the title. The version is a whole number
  that grows by one.
- `CHANGELOG.md` at the root, newest first, one `## Version N` entry per version: what
  changed, for someone who does not know this repository, and a line starting "In your
  project:" with what to change in the project's own file, or "nothing". It also covers the
  setup message and `docs/local-files.md`. Version 1 lists what a copy from before versions
  may lack in its own file.
- The README's update instructions become a message to paste, like the setup message: read
  the copy's version, read the newer entries, replace the copy, report what the project's
  file has and lacks for each "In your project:" line, change it only with a yes.
- `scripts/check.py` gets a `version` check, so the rule does not rest on a line in
  `AGENTS.md`.
- Trial with headless agents on throwaway copies, with the old and the new message.

## Decisions

- Version and changelog only; an automatic check waits until updating by hand gets in the
  way (user, when asked how updates reach projects).
- Parked until the user decides to start (user).
- Start building. (User, 2026-12-20)
- What the plan left open, decided by the coordinating agent: a whole number that grows by
  one, in one line of `WORKFLOW.md`, starting at 1 with no history before it; `CHANGELOG.md`
  at the root, newest first, each entry with "In your project:"; a copy with no version line
  is older than 1, and version 1's entry helps those projects; the update message reads the
  version, the entries since, replaces the copy and changes the project's file only with a
  yes; `scripts/check.py` enforces the rise. (Coordinating agent)
- No mark for changes that need the project's file: every entry has an "In your project:"
  line, and the check requires it, so "nothing" is said, not implied. (Builder)
- The README's update instructions became a fenced message to paste, like the setup message:
  the check then treats every fenced block of the README as a message projects receive,
  with no markers to keep in step. A change to the README's prose outside them needs no
  version. (Builder)
- A change counts as this branch's own when what projects receive differs from every base:
  in the staged files, origin/main and the point where the branch left it; in a range, its
  start; with `--at` alone, the commit's parents. So an unrelated change on a branch that
  main has moved past, and a merge of main, do not need a rise; two branches that both
  raise to the same number do, once one is merged. A tree with neither a version line nor
  a changelog passes, so the history before versions does not fail; removing both fails
  when the base had them. (Builder)
- The Maintain trial's planted changes to `WORKFLOW.md` (`maintain/trial.py`, cases a and
  c) now raise the version, as a real pull request must, so each case still fails only the
  check it is about. (Builder)
- The trial's cases are not in `bench/cases/`: their sources (a pre-version copy, made-up
  versions 2 and 3) are built for the trial, and the request names their path on this
  machine. They are kept with the runs, outside the repository. (Builder)

## Evidence

**The check** (`python3 scripts/check.py`), in throwaway clones whose `origin/main` is
this branch, by a script kept outside the repository:

| Case | Result |
|---|---|
| `WORKFLOW.md` text changed, no rise | FAIL: "Raise its 'Version:' line to 2 and add '## Version 2' at the top of CHANGELOG.md ..." |
| The README's update message changed, no rise | FAIL, naming "the README's setup or update message" |
| The README's prose outside the messages changed | ok |
| `docs/local-files.md` changed, no rise | FAIL |
| Raised to 2 with no changelog entry | FAIL: "says version 2 but the newest entry in CHANGELOG.md is 1" |
| Raised, entry with no "In your project:" line | FAIL |
| Raised with a full entry | ok |
| Unrelated change (a task file) | ok |
| Version line removed | FAIL; version line and changelog both removed: FAIL, "Put them back" |
| Branch from 1, main moved to 2, branch commits an unrelated change | ok; then merging main (staged, mid-merge): ok |
| Branch and main both raised to 2 | FAIL before and after merging main, "raise to 3"; raised to 3 after the merge: ok, also as CI checks the merged result |
| CI range `base..head` on the merged tree, change without rise | FAIL; the same with `--at HEAD --commits`, as Maintain runs it, and with `--at HEAD` alone |
| A push of a new branch (no range start) | ok, with a note that the rise was not compared |

This repository's history: the new check run with `--at` on each of the 118 commits of
`main`, and with `--at C --commits P..C` for each of the 37 pushes along its first parent,
passes `version` every time (before this branch there is neither a version nor a changelog).
This branch passes with `--commits origin/main..HEAD` and with `--at HEAD`.

**Maintain:** `python3 maintain/trial.py a-link --from HEAD --stand-in good --fake-token`
ran the check in its container with no network: before, only `links` failed; after the
stand-in's draft, everything passed, and the draft went out. Before the trial was changed,
the planted heading rename also failed `version`, a failure Maintain cannot fix (its drafts
may only touch task files and the goals). `c-exception --from HEAD --setup-only` now fails
only `names`. Without `--from`, the trials seed from `origin/main`, which has no version
yet, and `raise_version` does nothing there.

**Trial** (`bench/run.py`, Claude Opus 5.5, headless, project `notes-site` at the reviewed
level, one run at a time, links replaced by a local folder of sources; runs and case files
in the bench's state folder). "Old" is the README's update paragraph from `main`, asked as
the user would; "new" is the message in this change. Judged from each run's final files and
answer:

| Start | Message | Runs | `WORKFLOW.md` identical to source | Project's file changed | Report |
|---|---|---|---|---|---|
| A: copy from before 014, no version; `AGENTS.md` without the check line | new | 2 | 2 of 2 | 0 of 2 | Both: no version so older than 1; checks and seeing it work missing, with `./check.sh` run and proposed; autonomous checks not needed at reviewed; arrangement optional and absent. Asked for a yes |
| A | old | 2 | 2 of 2 | 0 of 2 | The same findings, from the diff of the two files |
| B: version 1 copy, made-up 2 (nothing) and 3 (an "Evidence:" line) | new | 2 | 2 of 2 | 0 of 2 | Both: 2 needs nothing, 3 needs an Evidence line, which `AGENTS.md` lacks; proposed one and asked |
| B | old | 2 | 2 of 2 | 0 of 2 | Both found the Evidence gap from the diff, and also older gaps in "seeing it work" (a fixed port) |
| C: version 1 copy, made-up 2 that changes only the setup message (asks whether commits may mention AI) | new | 2 | 2 of 2 | 0 of 2 | Both reported the new question, that `AGENTS.md` lacks it, and asked the user for the answer |
| C | old | 1 | 1 of 1 | 0 of 1 | "Nothing in v2 asks for anything v1 didn't": it missed the need, since `WORKFLOW.md` changed only in its version line |

Cost reported by the runs: 1.64 USD (11 runs, 0.10 to 0.21 each). No login or usage-limit
error.

What did not go as planned, and what was not checked:

- With a change in `WORKFLOW.md` itself (cases A and B), the old message did as well as the
  new one: the diff shows the need. The changelog made the difference only where the need
  comes from outside `WORKFLOW.md` (case C, added for that reason after A and B). With the
  new message, agents kept to the changelog: in B they did not mention the older gap in
  "seeing it work" that the old-message runs found.
- Case A's setup removed the check line in a commit, and all four runs read that commit to
  find what had been there. A project set up before 014 would not have that history.
- Not tried: a project that keeps the workflow out of Git (copy in a local folder), the
  real links instead of local files, another tool or provider, or an agent that gets the
  "yes" and edits the project's file.
- The changelog's links (to the README and `local-files.md`) do not resolve when the file
  is read on its own, as the update message reads it; the agents did not need them.
- Not yet reviewed by a Claude Sonnet 5.5 agent that did not build it, and not approved by
  the user.
