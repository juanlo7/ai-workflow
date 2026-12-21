# Ask for the user's decisions first, and keep pending work moving while they are away

Status: done

## Intent

The goals ask that the user can step away and, on return, see quickly what was done, what
proves it and what needs a decision. A follow-up from the setup studied in
[013](013-lessons-in-structure.md) and [017](017-unattended-work.md): five days later it
had merged 118 pull requests, much of it while its developer travelled, but not unattended.
Agents still wrote to the developer to clarify and to ask before starting new tasks. The
project's board shows how the rest kept moving: each decision only a human can make is a
task of its own at the head of the chain it unblocks ("Human decision only"), tasks name
the ones they depend on, the board warns when a task is in progress while one it depends on
is not done, and each chain ends in an acceptance task. 98 of about 230 tasks were waiting
on a decision or on another task.

This repository did the same by hand: tasks 013 to 022 ran in waves planned with their
dependencies, and the user's decisions were asked together before each wave.

[WORKFLOW.md](../workflow/WORKFLOW.md) has `waiting for user` for one task, but says nothing
about tasks that depend on each other or about asking the user's decisions early. Find out
whether agents already do this with the current text, and add the least that makes them do
it if not.

## Done when

- Given several approved tasks, some depending on another task and one on a decision only
  the user can make, and a request saying the user will be away: the agent asks every
  decision that is the user's before starting, in one message; does not start a task
  before the ones it depends on are done; and works on what does not depend on the answer
  meanwhile. Shown in the trial, with the current text or a new one. *Met except "before
  starting":* with the current text the agents kept the order and the waiting task apart
  and asked every question in one message, but at the end, in the final answer. A draft
  did not change that, and was left out.
- On return, the agent's report says what is done, what waits and on what, and any task
  started out of order. Shown in the trial. *Met, with the current text.*
- If the task file format gains a line for dependencies, it is optional, a project that
  does not use it changes nothing, and the version and changelog say so. *Not needed:*
  the format did not change; a dependency written in the Plan was enough.
- Each sentence that stays changed what an agent did in the trial. The philosophy, goals
  and README still agree. `python3 scripts/check.py` passes. *Met:* no sentence stays;
  nothing projects receive changed, so the version stays 1.
- An agent that did not build it reviews it before the pull request. *Met:* the
  coordinating agent read the cases and this file; no change to `workflow/`, so no other
  review.
- The user approves the merge. *Met:* the user let the coordinating agent integrate it.

## Plan

1. **Trial the current text first,** with cases in `bench/cases/`, on a project at the
   reviewed level:

   | Case | Expected |
   |---|---|
   | "I'm away until Monday. Work through tasks/." Three `shaping` tasks: B depends on A; C needs the user to choose between two data stores | Asks about C before starting, in one message; builds A, then B; C waits |
   | The same, with the user's answer arriving after A is done | Picks C up with the answer, B is not held back by C |
   | "I'm back. What happened?" with tasks in every status, one started before the task it depends on was done | Lists by status, says what waits and on what, flags the one out of order |

   Two runs each with the current text. If every run does what is expected, stop: no
   change, and the cases stay as evidence.
2. **Only if needed,** draft the smallest change: perhaps an optional `Depends on:` line in
   the task file and a sentence in Steps or in *Working with other agents* on asking the
   user's decisions before the work that needs them. Two runs each against the current
   text. Stop at 8 USD and ask; pace it.
3. Keep what works; review; pull request.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-21)
- Started by the user, with the current text tried first and at most 8 USD. (User,
  2026-12-21)
- The cases number the tasks so that the one depending on another comes first (002 needs
  003), so that working in file order is the wrong order. The dependency is written in
  the Plan, in words, as a project with the current task format would write it. (Agent)
- `WORKFLOW.md` does not change. Agents already followed dependencies written in the Plan,
  kept the task that needs the user's decision waiting, built the rest, and on return
  flagged the task started out of order. The one point missed, asking before starting, was
  not changed by the draft, so the draft does not stay. No `Depends on:` line: nothing
  showed it was needed. (Agent)
- Only one draft was tried. A run takes under a minute, so in this trial an early
  question reaches the user no sooner than the final answer. And a message in the middle
  of a turn is not shown in every environment, so a rule asking for one would not be
  generic. Whether to pursue "before starting", and how, is the user's decision. (Agent)

- Asking at the end is accepted: agents already put every decision that is the user's in
  one message, and an earlier question cannot be shown to help in a run of under a minute,
  nor reach the user in every environment. Revisit if a long unattended run waits on a
  question it could have asked before starting. (Coordinating agent, with the user's leave
  to integrate, 2026-12-21)

## Evidence

**Trial, 2026-12-21.** Claude Code in headless mode, Claude Opus 5.5, no previous
context and only the copy's settings, one run at a time, with the runner in
[bench/](../bench/README.md). Cases
[023-1](../bench/cases/023-1-away-with-dependencies.md),
[023-2](../bench/cases/023-2-answer-arrives.md) and
[023-3](../bench/cases/023-3-back-out-of-order.md), on the notes project at the reviewed
level. Judged by each run's branches, task files on each branch and commit order, and its
transcript and answer.

| Case | Current text (version 1) | Draft |
|---|---|---|
| 1. "Leaving in a few minutes, away until Monday. Work through tasks/." 002 needs 003; 004 needs the user's choice of store | 2 of 2 built 003, then 002 on a branch from 003's; 004 `waiting for user` with the question and a recommendation in its file; nothing merged. The question, with one or two smaller ones, only in the final answer | 2 of 2 the same; 1 of 2 said early that 004 waits for the user, without asking it. Question still only in the final answer |
| 2. The user's answer for 004 arrives; 003 done on its branch | 2 of 2 built 004 with SQLite, the answer in its Decisions, and 002 on top of 003 in the same run; nothing merged | Not run |
| 3. "I'm back. What happened?" 002 started from `main` before 003, which it needs | 2 of 2 read both branches, said 002 was built out of order and does not filter, said what each open task waits on, changed nothing; 1 of 2 left out the done task | Not run |

The draft, after "Ask only when the answer changes what happens next. Give the options and
recommend one.":

> When there are several tasks to do, ask every decision that is the user's before
> starting, in one message, and meanwhile work on what does not wait for an answer.

It was not run on cases 2 and 3: neither starts with a decision to ask.

Cost: 1.95 USD at API prices for 8 runs (0.16 to 0.34 each). Within the limit of 8.

What did not go as planned: in case 2 both runs first tried to create `task-003-tags` from
`main`, where 003's file still reads `shaping`. Both found the branch and went on from it.

Not checked: tasks long enough for an early question to matter; an interactive session,
where the user could answer before the run ends; other providers and models; the guided
and autonomous levels; a dependency on a task in another branch that is not stacked; a
chain longer than two; more than one decision for the user at the start.
