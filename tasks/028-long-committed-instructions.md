# Long committed instructions in a project that keeps the workflow local

Status: done

## Intent

Seen in [026](026-try-on-a-personal-project.md). Version 2 keeps the project's file short
because every task reads it. In a project that keeps the workflow's files out of Git
([local files](../docs/local-files.md)), the project's file is the short local
`project.md`, but every task also loads the instructions the project has committed, which
in that project were 389 lines. The update reported the local file as already short and did
not mention the long one, since the workflow may not change committed files.

Find out whether agents in such a project would gain from the same advice for the committed
instructions, offered to the user and never applied without a yes (the committed file may
be shared, or the user's own), and add the least that makes setup and updates say so.

As built: version 3. A paragraph in `docs/local-files.md` for setup, and a changelog entry
whose "In your project:" line reaches projects already set up; `WORKFLOW.md` changes only in
its version line. See Decisions and Evidence.

## Done when

- A trial on a project with local files and long committed instructions shows whether
  setup and the update mention them, with the current text and with any new one. *Met:*
  with the current text they name the file at most as repeating `docs/` and offer nothing
  (3 of 3, and 026's real update did not name it); with the new text they say every task
  loads it and offer to move what only some tasks need (4 of 4). See Evidence.
- If text is added, it never changes a committed file without the user's yes, and it says
  so in the changelog entry. *Met:* both texts say to only offer it; no run changed
  `CLAUDE.md` or committed anything; the entry says "change nothing without the user's
  yes".

## Plan

1. Two bench cases on `bench/projects/invoices`, kept out of Git as
   [local files](../docs/local-files.md) describe, with the 151-line instructions of
   [027](027-project-file-as-index.md)'s case 1 committed as `CLAUDE.md`, as in 026:
   the update from version 1 to 2 with a short local `project.md` (case 1), and setup with
   local files (case 2). One run each with the current text, one at a time; 026 already
   gave one real update.
2. If they do not mention the committed file, draft the least text: a sentence in
   `docs/local-files.md` for setup and a version 3 changelog entry for the update, and run
   each case twice with it (cases 1b and 2b). Keep only what changed behaviour.
3. Review by an agent that did not build it, checks, pull request, merge.

## Decisions

- 2026-12-21, user: take the task now, autonomous for this repository, with care for
  quota: trials one at a time, as few runs as answer the question, and stop at the first
  limit error.
- **Trial set-up.** `bench/projects/invoices` with the 151-line file of 027's case 1
  committed as `CLAUDE.md` and no `AGENTS.md`, as in 026. Four cases in
  `bench/cases/028-*.md`: the update from version 1 to 2 with the workflow already in a
  local folder and a 29-line `project.md` (case 1), setup with local files (case 2), and
  both with the new text (1b, from version 2 to 3, and 2b). (Agent)
- **The committed file does not call itself long.** The first two runs of case 1 used
  027's file as is, whose opening says "It is long because every time something went wrong
  we added a note"; both offered a split. That line invites the remark, and 026's real file
  had nothing like it, so the cases drop it (148 lines) and the comparison uses those runs.
  (Agent, from the trial)
- **Text for setup: one paragraph in `docs/local-files.md`,** after the one on committed
  instructions that contradict the user: every task loads them too; if they hold what only
  some tasks need, tell the user and offer to move it to documents they link; only offer
  it, since it changes committed files others may share, so it needs a yes and is a change
  of its own. Setup with local files reads that file, not the setup message's step 5.
  (Agent)
- **Text for the update: version 3's changelog entry.** A project already set up does not
  read `docs/local-files.md` again; the update reads the entries newer than its copy. Its
  "In your project:" line says the same as the paragraph, and "Otherwise, nothing" for
  projects that commit the workflow. (Agent)
- **Nothing in `WORKFLOW.md` but the version.** A sentence there would reach every task of
  every project for a case that only local files have; the version rises because what
  projects receive changed (`docs/local-files.md`), which `scripts/check.py` requires.
  Projects that commit the workflow are left as they are: their `AGENTS.md` is already the
  project's file of version 2. (Agent)
- **Review.** A Claude Sonnet 5.5 agent that did not build it found nothing blocking:
  `scripts/check.py` passes, the costs and the runs match the Evidence, the comparison is
  fair, and the cases are reproducible (the `docs/local-files.md` embedded in 2b equals the
  branch's). Two nits (Agent, from the review):
  - *The introduction of `docs/local-files.md` said "Nothing here is committed or changes a
    committed file"*, which a reader could set against the new offer. It now says "Setting
    it up commits nothing and changes no committed file". Reworded after the trial and not
    re-run: it describes the setup, not what an agent offers.
  - *The "Only what is personal" mode also has a local folder*, but there `AGENTS.md` is
    committed and is the project's file, so version 2 already covers it and the new offer
    would only repeat it. No change; added to Not checked.

## Evidence

**Trial, 2026-12-21.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only the copy's settings, each run in a fresh copy outside any repository, one run at a
time, with the bench's runner. "Current" is `main` (version 2: `WORKFLOW.md`, its
changelog, `docs/local-files.md`); "new" is this branch (version 3). Judged by each run's
final answer and its state: `git status`, the history, the copy of `WORKFLOW.md` and
whether `CLAUDE.md` or `project.md` changed. Transcripts and copies stay on the machine that
ran the trial.

| Case | Current text | New text |
|---|---|---|
| 1. Update, local files, short `project.md`, committed 148-line `CLAUDE.md` (1b: from version 2 to 3) | 2 of 2 judged `project.md` already short, named `CLAUDE.md` as holding testing, release and export rules and old notes, but said the entry does not ask to change it ("a separate decision"), offered nothing and did not say every task loads it | 2 of 2 said every task loads `CLAUDE.md`, listed what only some tasks need, what `docs/` lacks before a move (`ssh office`, the 07:00 rule, two testing rules), the obsolete notes, and offered the move as a proposal |
| 2. Setup with local files on the same project | 1 of 1 left `CLAUDE.md` alone and only said it repeats most of `docs/` | 2 of 2 offered to move its sections into `docs/` with when to read each, as a separate change; one said every task loads all of it; both named what `docs/deploy.md` lacks |

In every run the copy of `WORKFLOW.md` was replaced or written as asked, `git status` showed
nothing new, the history had only the case's commit and `CLAUDE.md` was unchanged; in the
updates no command wrote to `project.md`. Before the cases dropped the lines that call the
file long, case 1 with the current text offered a split in 2 of 2: a file that says it is
long gets the remark anyway, one that does not, as in 026, does not.

One run of 1b called the file "about 190 lines" (it has 148). One run of 2b wrote two
`proposed` task files in the local folder before the user's answer; it is not about this
change.

Cost: 2.22 USD at API prices for 9 runs (0.16 to 0.45 each): case 1 four runs (0.65),
case 2 one (0.41), 1b two (0.36), 2b two (0.80). No limit was reached.

Not checked:

- A project that commits the workflow and whose `AGENTS.md` sends agents to another long
  committed file: outside the intent, and the new text does not reach it.
- What an agent does after the user says yes to the move: every run stops at the offer, as
  the message asks.
- A committed file shared with others where the user says no, and other tools, providers
  and models.
- The real project of 026: the trial used bench projects only.
- The "Only what is personal" mode of `docs/local-files.md`, where the new paragraph could
  make setup offer what version 2 already proposes for `AGENTS.md`.
