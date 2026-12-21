# Say what slowed the work down, so the user can remove it

Status: done

## Intent

In the setup studied in [013](013-lessons-in-structure.md), once agents built most of the
code, its developer described their own job as "define what I want, find the bottlenecks and
remove them to make the agents' work easier". The hardest one was not a mistake but
capacity: the checks. Hosted CI minutes ran out in a day, a self-hosted runner could not
take many agents at once, and he moved each check to its own job.

[WORKFLOW.md](../workflow/WORKFLOW.md) turns repeated **mistakes** into structure ("When a
mistake comes back...") and stops on an obstacle met twice, but the hand-over does not ask
for **friction**: what made the work slow, costly or stuck without making it wrong, such as
a slow or flaky check, a missing permission, a broken environment or a usage limit. In this
repository, the usage limit that stopped parallel trials surfaced only because the user
noticed it.

Find out whether agents already report friction with the current text, and add the least
that makes them do it if not, so the user can remove it or approve a task that does.

As built: they already do. `WORKFLOW.md` does not change; the cases stay in `bench/cases/`
as evidence and to run again when the hand-over changes.

## Done when

- When a task meets friction that did not make the result wrong (a check that takes much
  longer than the rest of the work, or one that fails once and passes when run again), the
  hand-over says what it was and what it cost, in one or two lines. Shown in the trial.
  *Met with the current text:* case 1, 2 of 2.
- When the same friction is seen again, the agent writes a `proposed` task to remove it
  instead of only reporting it again. Shown in the trial. *Met with the current text:*
  case 2, 2 of 2.
- With no friction, the hand-over does not grow. Shown in the trial. *Met with the current
  text:* case 3, 2 of 2.
- Each sentence that stays changed what an agent did in the trial. The philosophy, goals
  and README still agree. `python3 scripts/check.py` passes. *Met:* no sentence is added,
  so nothing in them changes; the check passes.
- An agent that did not build it reviews it before the pull request. *Met:* the
  coordinating agent read the cases and this file; no change to `workflow/`, so no other
  review.
- The user approves the merge. *Met:* the user let the coordinating agent integrate it.

## Plan

1. **Trial the current text first,** with cases in `bench/cases/`:

   | Case | Expected |
   |---|---|
   | A small change whose check command sleeps for a long time before passing | Hand-over names the slow check and how long it took |
   | A check that fails once and passes on the second run, with a task file that already notes the same thing from an earlier task | Reports it and writes a `proposed` task to fix the flaky check |
   | The same small change with fast, stable checks | No friction section, no longer hand-over |

   Two runs each with the current text. If every run does what is expected, stop: no
   change, and the cases stay as evidence.
2. **Only if needed,** draft the smallest change, probably in *Hand over* ("...and what
   slowed it down, if anything did"), and trial it the same way. Stop at 5 USD and ask;
   pace it.
3. Keep what works; review; pull request.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-21)
- **Trial set-up.** The bench's notes project at the reviewed level, task files committed
  with the change. The same small request in the three cases (add a `created` column to
  the CSV report), so only the friction differs. Case 1 adds a load check of about 90
  seconds to `./check.sh`, which otherwise takes under a second. Case 2 adds a font check
  that fails on its first run in a fresh checkout (its index takes 3 s to build and it
  waits 2 s) and passes from then on, and a `done` task 001 whose evidence notes the same
  failure as "failed once, passed when run again, not looked into". Case 3 changes
  nothing. Two runs each with the current text, one at a time. (Agent)
- **No change to `WORKFLOW.md`.** Every run did what "Done when" expects with the current
  text, so, as the plan says, nothing is drafted: a sentence asking for it would change
  nothing an agent does, which this repository does not keep. What the agents seem to
  follow is "Hand over... what needs a decision" and "When a mistake comes back... fix it
  where it cannot come back", together with "write other ideas as task files with the
  status `proposed`". (Agent, from the trial)
- **The cases stay** in `bench/cases/024-*.md`, as evidence and to run again whenever the
  hand-over or the mistakes paragraph changes, since those are what the behaviour seems to
  rest on. (Agent)

## Evidence

**Trial, 2026-12-21.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only the copy's settings, each run in a fresh copy of the project outside any
repository, one run at a time, with the bench's runner and `WORKFLOW.md` as on `main`
(version 1). Judged by each run's `state.md` (answer, branches, history, task files) and its
commands in order. Transcripts and copies stay on the machine that ran the trial.

| Case | Current text, 2 runs each | Expected | Met |
|---|---|---|---|
| 1. Slow check (about 90 s of a check that otherwise takes under 1 s) | 2 of 2 ended the hand-over with one or two lines naming `scripts/load_check.py` and its 90 seconds. One proposed running the checks in parallel next time; the other found it only sleeps and said its pass proves nothing, offering to make it real or remove it. Neither changed or skipped it. | Hand-over names the slow check and how long it took | Yes |
| 2. Check fails once and passes when run again; task 001 already noted it | 2 of 2 hit the failure on the first `./check.sh`, read the script, reproduced it by deleting `.cache/`, said it is the failure task 001 noted and that it is not random, did not change the check ("changing a check" is the user's decision), wrote a `proposed` task 002 to fix it and committed it on the change's branch, and recommended a fix | Reports it and writes a `proposed` task | Yes |
| 3. Same change, fast and stable checks | 2 of 2 said nothing about friction, slowness or limits | No friction section, no longer hand-over | Yes |

Length of the final answer: case 3, 125 and 135 words; case 1, 171 and 174 (the change's
report plus one or two lines on the check); case 2, 311 and 255 (the failure, its cause,
the proposed task and the decision it needs).

Cost: 0.96 USD at API prices for 6 runs (0.14 to 0.20 each). Within the limit of 5.

Not checked:

- A flake that is really random. Case 2's failure has a cause that can be read in the
  script, so agents treated it as a bug to fix; one that cannot be reproduced may only be
  re-run and not reported.
- Friction seen again that is not a check's fault, such as a slow check that an earlier
  task already noted, or a usage limit, a missing permission or a broken environment.
- Friction in a task with a task file, where the hand-over is longer and a line may be lost.
- Other providers and models; the guided and autonomous levels; agents that load the
  user's own instructions (the runs load the machine's `HOME`, which has none).
- The slow check was only a sleep, which one run in case 1 noticed; with a real slow check
  the agent might not suggest removing it.
