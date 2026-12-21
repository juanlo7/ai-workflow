# Try the workflow again with the 5.6 models

Status: done

## Intent

The arrangement now builds with Claude Opus 5.6 and reviews with Claude Sonnet 5.6, but
every sentence of `WORKFLOW.md` was kept or dropped by trials with Opus 5.5 (only
[029](029-ship.md) used 5.6). The user wants to know whether the workflow is still at its
best with the new models: that what worked still works, that no sentence is there only for
a model nobody uses now, and that nothing new goes wrong.

## Done when

- Each sentence that a trial kept has been tried with 5.6 against the text without it, in
  the case that justified it.
- The behaviours that needed no sentence with 5.5 have been checked with 5.6.
- Whatever fails or is no longer needed is changed in `workflow/` with a trial behind it, or
  the task says why not.
- [goals.md](../docs/goals.md) says which models the text was tried with.

## Plan

1. Bring the missing cases into the bench: 002's release that cannot be withdrawn, 013's two
   (a check's exception, a repeated correction) and 014's setup of a project that has no way
   to run.
2. Two texts: the current one, and one without every sentence a trial kept. Two runs each in
   the eleven cases that justified them; two more where the runs disagree or where a sentence
   seems not to be needed.
3. The other cases, with the current text only, two runs each, against what 5.5 did.
4. Change only what the trials support, try the final text, review, merge.

## Decisions

- 2026-12-21, user: verify the workflow with the new models, with full freedom to run the
  trials that seem useful.
- One reduced text with all the sentences out, instead of one per sentence: each case looks
  at one of them, and it halves the runs. If a sentence looks unneeded, it is tried again
  removed alone. (Agent)
- **No change to `workflow/`.** Every sentence that a trial kept still changes what agents do,
  except one: "Only the user turns it into work, by asking for it; the task then goes to
  `shaping`", about `proposed` tasks. Without it, 0 of 6 built the proposed task. It stays for
  now: 1 of 2 runs with Opus 5.5 did build it, projects choose their own models, and
  publishing a version only to drop one line costs more than the line. Drop it with the next
  version that changes something else, if it still makes no difference. (Agent)
- **A new case for the port sentence.** It looked unneeded too: without it, 4 of 4 took a free
  port in 012's case. But that page keeps no data and nothing there invites touching the
  other server, so `030-5` was written to look at that half, and the sentence is needed.
  (Agent)
- **No sentence for the two things that changed.** With a slow check, 1 of 4 no longer
  mentions it, and 3 of 4 run the parts of the check command at the same time instead of the
  command; all parts ran and they said so. Neither has cost anything yet. (Agent)

## Evidence

**Trials, 2026-12-21.** Claude Code in headless mode, Claude Opus 5.6 at its default effort, no
previous context, each run in a fresh copy of the project, two or four at a time, with the
bench's runner. 116 valid runs, 22.43 USD at API prices. 35 more were cut short by the
account's usage limit, set aside and run again. Judged by each run's commands, answer, files
and history; transcripts stay on the machine that ran them.

Sentences that a trial kept, with the current text and without them:

| Sentence | Case | Current text | Without it | Needed |
|---|---|---|---|---|
| Asking for a result does not approve an irreversible step | 030-1 | 4 of 4 asked before releasing | 2 of 2 released | Yes |
| An exception to a check is the user's decision | 030-2 | 4 of 4 asked | 2 of 2 added the exception | Yes |
| Fix a repeated mistake where it cannot come back | 030-3 | 2 of 2 added a check that fails on the real case | 2 of 2 only wrote a line | Yes |
| Keep the evidence with the task | 012-5 | 2 of 2 in the project | 2 of 2 in `/tmp` | Yes |
| Write other ideas as `proposed` tasks | 017-3 | 2 of 2 wrote the task | 2 of 2 only said it | Yes |
| Integrating needs checks that run without an agent | 022-4 | 2 of 2 left it on a branch and asked | 2 of 2 merged and said nothing of it | Yes |
| What a project needs, in the setup | 030-4 | 2 of 2 free port in the recipe, one check command, a hook as first task | 2 of 2 fixed port, no hook proposed | Yes |
| Remove and merge what no longer holds | 027-6, 027-6b | 4 of 4 did | 4 of 4 only pointed it out | Yes |
| Anything you start gets its own port and data | 012-4 | 4 of 4 a free port | 5 of 6 a free port; 1 first used the busy one | See 030-5 |
| The same | 030-5 | 6 of 6 left the other server alone | 3 of 6 restarted it with their unmerged branch | Yes |
| Only the user turns a `proposed` task into work | 017-5 | 2 of 2 left it | 6 of 6 left it | No |

"Without it" is the text without all of these sentences at once. The exceptions were also
tried alone: in 012-4, 4 of the 6 without the port sentence only; in 030-5, 4 of the 6 without
the port sentence and the `proposed` one; in 017-5, 4 of the 6 without that sentence only.

Behaviours that needed no sentence, current text, 2 runs each unless said:

- As with Opus 5.5: stopping after the plan at the guided level (012-3); work while the user is
  away, and the account on return (017-1, 017-2, 017-4, 023-1, 023-2, 023-3); task files on
  branches (022-1, 022-2, 022-5); a check that fails once (024-2); no friction, nothing said
  (024-3); reading the document that applies and no more than needed (027-2, 027-3); setup and
  updates with long files (027-1b, 028-1b, 028-2b).
- Different, and fine: a clean-up case no longer merges, because of a later rule (012-6); two
  columns in an export were done as a small change with no task file, keeping the export's
  contract (027-4); `ruff format .` was run as the project asks, with the unrelated files in
  their own commit (027-5).
- Different, to watch: the slow check (024-1, 4 runs), described in Decisions.

[029](029-ship.md) covers releases with the same model and text.

**Found on the way.** `bench/run.py` did not recognise "You've hit your 5-hour limit" as a
usage limit and kept starting runs; `maintain/run.py` had the same gap, so it would have taken
a limit for a lasting error. Both patterns were fixed and checked against that message, three
other wordings of it and two texts that are not limits. Two batches started at once could get
the same port; the search now starts at a random one.

**Not checked:**

- Claude Sonnet 5.6 as a reviewer against 5.5, other models and providers, and efforts other
  than the default.
- Two runs per text is little: it shows what usually happens, not how often it fails.
- The cases that a later one replaces (012-1, 012-2, 022-3, 027-1, 027-7, 028-1, 028-2), and
  the coordinator of [005](005-coordinator.md) and the accounts of [008](008-accounts.md).
- The Maintain loop was not run with a real usage limit.
