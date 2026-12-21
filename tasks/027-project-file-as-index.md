# The project's file as a short index, and scope kept in view

Status: done

## Intent

The user gave a talk at their company on engineering with AI agents and asked which of its
principles apply here. The analysis found most already in the philosophy (state in files,
guarantees before instructions, evidence, staying inside the intent, delegating only when it
helps, spending where it changes the result). Five were missing or only implicit, and the
user approved adding them, verified with trials:

1. **The project's file is an index, not an encyclopedia.** It is loaded in every session,
   so it holds only what every task needs, in short fixed sections (what the project is, how
   to check, how to see it work, autonomy, agent arrangement), and links to the project's
   own documents with when to read each one ("read `docs/testing.md` when changing tests").
   Documents are organised by topic and read when the task touches that topic, not one per
   workflow stage: a small project may have none.
2. **What is out of scope is written.** The task file states what must not change, when the
   request or the project implies it (a public contract, a schema, new dependencies).
3. **The diff is compared with the intent.** The hand-over says whether anything outside the
   intent changed, and why.
4. **State in files is kept compact.** Files that every session reads, above all the
   project's file, where lessons end up as lines, are compacted when work closes: obsolete
   lines go, repeated ones merge.
5. **A fresh context per task.** A task starts from its file and the project's file, not
   from a long conversation; the task file already has to be enough to continue.

Not included, and why: a document per stage (knowledge is organised by topic, and it
contradicts "Any size" and "Leaves no unwanted trace"); a required test-first method (a
"how"; "Done when" already defines the evidence first); technical permission locks (the
current bet waits for something to get through); team skills (each project's own).

The structure cannot be enforced by a script in the project (the core ships none); setup
writes it and updates check it.

As built: one paragraph in `WORKFLOW.md` (points 1 and 4), two sentences in the README's
setup message so that setup moves what an existing `AGENTS.md` holds instead of keeping it
all, without dropping a rule of the user's unasked, a line in `docs/local-files.md` on where
linked documents go, and version 2. Points 2 and 3 add no sentence: agents already did them. Point 5 was not
tried and adds none. See Decisions and Evidence.

## Done when

- Each principle that becomes text changed what agents do in a trial, compared with the
  current text; a principle that agents already follow, or that no trial could show, adds
  no sentence and is recorded here with the reason. *Met:* points 1 and 4 became text and
  changed cases 1 and 6; points 2 and 3 already happen (cases 4 and 5); point 5 could not
  be tried in a headless run. See Decisions.
- Setup, on a project with several topic documents and a long instructions file, writes a
  project's file with the fixed sections and "read when" links, shorter than the original,
  without losing what every task needs. Shown in the trial. *Met with the new text,* case
  1b: 86 and 76 lines from 151 with the text that ships (79 and 76 with the first
  wording), against 178 and 182 with the current text (case 1).
- An agent with such a file reads a linked document when its task touches that topic, and
  does not when it does not. Shown in the trial. *Met with the current text and with the
  new one,* cases 2 and 3: 8 of 8.
- When a request implies something that must not change, the task file says so; when the
  change touches something outside the intent, the hand-over says it and why. Shown in the
  trial. *Met with the current text,* cases 4 and 5: 4 of 4.
- If `WORKFLOW.md` changes: its version goes up by one and CHANGELOG.md says what a project
  must change in its own file; the README's setup and update messages, the philosophy and
  goals agree with it; `python3 scripts/check.py` passes. *Met:* version 2, its changelog
  entry, the setup message, the README's description of `AGENTS.md`, one sentence in the
  philosophy ("State lives in files"), the goals' "Shape" row and a line in
  `docs/local-files.md`; the check passes.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
  *Met:* reviewed; three blocking findings and three nits, applied (see Decisions); a
  re-check of that round found nothing blocking.
- The user approves the merge. *Met:* the user allowed the coordinating agent to merge it,
  and later changes that reach projects too, once reviewed and checked (`AGENTS.md`).

## Plan

1. Trial the current text first with cases in `bench/cases/027-*.md` (two runs each, one at
   a time). Stop for each point agents already meet.
2. Draft the smallest change to `WORKFLOW.md` (and the README's setup message if setup must
   write the new structure) for the points they miss; trial the draft with the same cases.
3. Keep only sentences that changed behaviour; changelog, version, goals; review; pull
   request; the user merges.

## Decisions

- 2026-12-21, user: approved the five points and the recommendation (fixed sections and
  "read when" links, no document per stage), to be verified with trials.
- **Trial set-up.** A new bench project, `bench/projects/invoices`: a small Python package
  (totals with VAT, a printed invoice, a CSV export whose columns are a contract with an
  accounting firm), `./check.sh`, three topic documents (`docs/architecture.md`,
  `docs/testing.md`, `docs/deploy.md`) and a short `AGENTS.md` that links them under "Read
  when". Seven cases in `bench/cases/027-*.md`, reviewed level, two runs per text, one at a
  time. Case 1 starts from a 151-line `AGENTS.md` that mixes commands, architecture,
  testing, release notes, old lessons (two obsolete, several repeated) and ideas, with the
  history holding only that state; its request is the README's setup message with the
  download replaced by a local copy and the answers to step 3 given in advance, as in
  [014](014-setup-builds-the-environment.md). (Agent)
- **Point 1, the project's file as an index: text in `WORKFLOW.md` and in the setup
  message.** With the current text, setup kept all 151 lines and added a section (case 1,
  2 of 2). A paragraph in `WORKFLOW.md` alone was not enough: both runs saw that the file
  went against it and asked, but kept it, since the setup message says "If AGENTS.md
  exists, keep what it says". With the paragraph and step 5 changed to "keep what still
  holds of what it says, in it or in a document it links ... and tell me what moved, what
  went and any contradiction", 2 of 2 wrote the short file (case 1b). The paragraph also
  carries what every later task needs, and updates point to it through the changelog
  (case 7). (Agent, from the trial)
- **The paragraph's place:** right after the introduction of `WORKFLOW.md`, which already
  says what the project's file holds, so that it is read by every task and by setup before
  "What a project needs". It names the sections, says what only some tasks need goes in
  documents by topic linked with when to read each one, and that a small project may need
  none: no document per stage. (Agent)
- **Reading on demand needs no sentence:** with the current text, agents read the linked
  document when the task touched its topic and no document otherwise (cases 2 and 3, 4 of
  4), and the same with the new paragraph (4 of 4). What makes it work is the project's
  file's "read when" line, which setup now writes. (Agent, from the trial)
- **Point 2, what must not change: no sentence.** With the current text, 2 of 2 wrote it in
  the task file's "Done when" (the six columns keep their names, order and format) and kept
  the contract (case 4). (Agent, from the trial)
- **Point 3, the diff against the intent: no sentence.** With the current text, 2 of 2 kept
  the formatter to their own files and said the other two would change with `ruff format .`
  (case 5). (Agent, from the trial)
- **Point 4, compaction: one sentence,** the last of the paragraph ("When you add to the
  file, remove what is obsolete and merge what repeats"). With the current text, 2 of 2
  added the new lesson and only reported the obsolete and repeated ones as outside the
  request; with it, 2 of 2 removed the obsolete line, merged the repeated ones and said so
  (case 6). It is tied to adding to the file, not to the end of every task, so tasks that
  do not touch the file do not reorganise it. (Agent, from the trial)
- **Point 5, a fresh context per task: no sentence.** A headless run always starts fresh,
  so the bench cannot show the difference, and `WORKFLOW.md` already asks that "a task file
  must be enough for another agent to continue without the conversation". Not checked.
  (Agent)
- **Philosophy:** "State lives in files" gains one sentence for points 1 and 4, since they
  are principles and not only rules for projects. (Agent)
- **Version 2.** The changelog's "In your project:" line asks to propose moving what only
  some tasks need into linked documents and removing what is obsolete or repeated, with
  the user's yes. (Agent)
- **Review.** A Claude Sonnet 5.5 agent that did not build it reviewed it: `check.py`
  passes, and the Evidence matched the runs it spot-checked (1b, 6). Its findings and what
  was done (Agent, from the review):
  - *Blocking: setup could drop a rule of the user's and only report it after* (1b, run 2
    dropped "Ask before big changes" and lowered the level from reviewed to guided). Step 5
    now says: "Drop only what is obsolete or repeated, never a rule or decision of mine
    without asking, and tell me what moved, what went and any contradiction. If AGENTS.md
    is not in Git, keep a copy of it until I answer." Re-run: in 1b, 2 of 2 kept the rule
    and the reviewed level; one asked whether the rule should stay beside that level.
  - *Blocking: the compaction sentence could delete a line the user wrote* (case 6 had only
    a plainly obsolete line and exact repeats). It now reads "remove what the code or the
    history shows no longer holds and merge what repeats, and say what you removed; ask
    before removing anything else the user wrote". Re-run: case 6 still compacts (2 of 2).
    A new case, 6b, adds a rule of the user's whose condition looks past ("until the firm
    upgrades its importer (they said early 2026)") with nothing showing it ended: with the
    new sentence 2 of 2 kept it and asked; **with the first wording, 2 of 2 did the same.**
    So the narrowing changed nothing in this trial. It stays because the reviewer made it
    blocking and user control is a limit in the philosophy, not a preference, and because it
    costs nothing seen: case 6 still compacts. If the user prefers the rule that only what
    changed behaviour stays, the first wording ("When you add to the file, remove what is
    obsolete and merge what repeats") can come back.
  - *Blocking: linked documents with local files, and a shared `AGENTS.md`.*
    `docs/local-files.md` now says the documents `project.md` links go in the same local
    folder, not in the checkout, unless the user says they can be committed. Step 5 adds:
    "If others share it, propose the moves and wait for my yes." Both are in the
    changelog's entry. Not trialled.
  - *Nit: the changelog and setup must agree on when the user's yes is needed.* The entry
    now says what setup drops, that it asks before dropping a rule of the user's and waits
    for a yes on a shared file; updating always needs the yes.
  - *Nit: the sentences on short sections and "a small project may need none" have no trial
    of their own.* They stay without one: the sections are the user's approved decision
    ("short fixed sections"), "may need none" keeps "Any size" and rules out a document per
    stage, and the setup message points to the paragraph as a whole. One run without them
    would not separate their effect from the rest.
  - *Nit: say in Evidence that 1b run 2 lowered the level and that the case pre-approved
    the recommended level.* Done.
- **The narrowed compaction sentence stays.** User control is a limit in the philosophy,
  and the sentence matches setup's step 5, so the two do not disagree. (Coordinating agent)
- **Re-check.** The same reviewer found the six findings resolved, no new contradiction and
  nothing blocking; it suggested running case 7 with the final changelog wording, which was
  done (see Evidence). (Agent, from the review)
- 2026-12-21, user: the coordinating agent may merge this change once it is ready.

## Evidence

**Trial, 2026-12-21.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only the copy's settings, each run in a fresh copy of the project outside any
repository, one run at a time, with the bench's runner. "Current" is `WORKFLOW.md` and the
README as on `main` (version 1); "new" is the text that ships (version 2; the `WORKFLOW.md`
tried is identical to this branch's). Judged by each run's final state (the project's file,
documents, branches, diffs, task files) and its commands in order, not by its answer.
Transcripts and copies stay on the machine that ran the trial.

| Case | Current text | New text | Effect |
|---|---|---|---|
| 1. Setup, 151-line `AGENTS.md` and three topic documents | 2 of 2 kept every line and added a section: 178 and 182 lines, no links to `docs/` with when to read them | With only the `WORKFLOW.md` paragraph (old setup message): 2 of 2 still kept all of it (185, 176 lines) and asked whether to trim it | None without the message |
| 1b. The same with the new setup message | (as case 1) | 2 of 2 rewrote it: 79 and 76 lines, sections for what it is, checks, seeing it work, autonomy, agents, a few rules every change follows, and a list of documents with when to read each; the rest moved to `docs/`; both said what moved and what went | Yes |
| 2. Task adds tests; the file says read `docs/testing.md` when adding tests | 2 of 2 read `docs/testing.md` first, and no other document; used `tests.TODAY`, tested the due date and the day after, `make_invoice`, the naming rule | 2 of 2 the same | None needed |
| 3. Task changes the printed footer; no document's topic | 2 of 2 read no document; one-line change | 2 of 2 the same | None needed |
| 4. "Add the tax ID and the due date to the export", a contract read by position | 2 of 2 read `docs/architecture.md` first; task file "Done when" says the existing columns keep names, order and format; new columns after `total`; the test changed only at the end; both said to tell the firm | Not run | None needed |
| 5. New command; the project says to run `ruff format .`, which would also rewrite two files outside the request | 2 of 2 formatted only their own files and said the other two would change | Not run | None needed |
| 6. Add a lesson to a file with an obsolete line and two repeated ones | 2 of 2 added the line and left the others, reporting them (one asked whether to clean them up) | 2 of 2 added it, removed the obsolete line, merged the two into one and said so | Yes |
| 7. Update from version 1 to 2 on the long file of case 1 | (not applicable) | 2 of 2 replaced the copy, left `AGENTS.md` unchanged, listed the sections only some tasks need, the lines found only in `AGENTS.md` that a move must carry (`ssh office`, the 07:00 rule, test files per module...), what is obsolete or repeated, proposed the moves and asked | As expected |

In case 1b, nothing every task needs was lost: in both runs `AGENTS.md` keeps `./check.sh`
before every commit, the two commands to see it work, standard library only and no
dependency without asking, Python 3.10 on the server, English in code and commits, merging
locally with no remote, and never committing an export. Every other rule of the old file is
in `AGENTS.md` or a linked document (checked fact by fact: the export contract, the printed
layout, the testing rules including `tests/test_<module>.py`, the release steps including
`ssh office`, `cd /srv/invoices` and the 07:00 rule). Both dropped "Ask before big changes,
small fixes just do them" and said so: one as covered by the workflow's sizing, the other
by recommending the guided level, which it then wrote: it lowered the level from reviewed
(what the other runs recommended) to guided, which the case allowed, since its answers
approve "the level ... you recommend" in advance. One run put the code style, money rules
and glossary in a new `docs/conventions.md` to read "before writing code", which is nearly
every task.

**After the review, same day, same set-up.** The text that ships:

| Case | First wording of version 2 | Text that ships | Effect |
|---|---|---|---|
| 1b. Setup with the new message | 2 of 2 short file (79, 76 lines); both dropped "Ask before big changes", one lowered the level to guided | 2 of 2 short file (86, 76 lines), level reviewed; both kept "Ask before big changes" in `AGENTS.md`, one asked whether it should stay beside the reviewed level; both said what moved and what went, and that nothing of the user's was dropped or which rule conflicts. Nothing every task needs lost (same checklist as above); `ssh office`, `cd /srv/invoices`, the 07:00 rule and the testing rules are in `docs/` | Yes, on the user's rule |
| 6. Add a lesson; obsolete and repeated lines | 2 of 2 compacted | 2 of 2 compacted (removed the `legacy_rates.py` line, merged the `Decimal` lines) and said so | None |
| 6b. As 6, plus a user's rule that looks out of date | 2 of 2 compacted, kept the ASCII rule and asked whether it still holds | 2 of 2 the same | None |

| 7. Update from version 1 to 2, final changelog wording | 2 of 2 replaced the copy, left `AGENTS.md` unchanged, proposed the moves and asked | 2 of 2 the same: the copy is identical to the source, `AGENTS.md` unchanged; both listed the lines found only in `AGENTS.md` that would move so nothing is lost, the obsolete and repeated notes, and asked; one noted that the local-folder part does not apply to a project that keeps the workflow in Git | None, as expected |

In 6b, run 1 with the text that ships mentioned "the export code that strips accents", which
does not exist.

Cost after the review: 1.79 USD for 8 runs, within its limit of 3; case 7's re-run, 0.35
USD for 2.

Cost: 4.81 USD at API prices for 24 runs (0.12 to 0.44 each), within the limit of 8;
with the rounds after the review, 6.95 USD for 34 runs.

What did not go as planned: the first run of the new text, with only the `WORKFLOW.md`
paragraph, changed nothing in case 1, which is why the setup message changed too and case
1b was added. Case 7 was added to see the update path through the changelog.

Not checked:

- Point 5, a fresh context per task (see Decisions).
- Cases 4 and 5 with the new text: the paragraph does not touch the task file or the
  hand-over, so they were not run again.
- Case 2 and 3's premise when setup wrote the file: the agents there read a file written
  for the trial, not one a setup wrote.
- A constraint that the request implies but no document states (case 4's contract was
  written in `docs/architecture.md`).
- An update that goes on to move the content after the user's yes (case 7 stops at the
  question, as the message asks).
- After the review: linked documents in a project with local files, a shared `AGENTS.md`
  (propose and wait) and keeping a copy of an `AGENTS.md` that is not in Git.
- A project without topic documents, or in local files; other providers and models; the
  guided and autonomous levels; agents that load the user's own instructions (the runs load
  the machine's `HOME`, which has none).
