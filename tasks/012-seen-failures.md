# Guard against the failures seen in practice

Status: done

## Intent

The user asked which principles from the agent setups they collected and from our own
trials the workflow does not meet, and which would be useful and necessary. The analysis
found six. Each has a failure seen in practice behind it, and none reaches a project today:
a project gets [WORKFLOW.md](../workflow/WORKFLOW.md) and the setup message, and these are
only in the [philosophy](../docs/philosophy.md) or nowhere.

1. **Learn from repeated failures.** The philosophy says a piece exists to fix a repeated
   failure, and that a script does what is deterministic. `WORKFLOW.md` has that loop only
   for the autonomy level and the arrangement. Nothing tells an agent in a project to turn a
   correction the user makes twice into a line in the project's file, a script or a check.
2. **A check weakened to pass is not evidence.** In [005](005-coordinator.md), task B added
   an ignore to the design detector in both rounds. Round 1's report said the detector was
   clean without saying that it ran on the sources only: the one wrong claim that reached the
   pull request.
3. **Asking for a task does not approve its plan.** In 005's round 2, in a guided project, a
   builder skipped the stop for the plan because the user had asked for the task to be done.
   It also decided alone a visible behaviour (the print shortcut waits up to 3 seconds for
   the fonts) that round 1 asked the user about. `WORKFLOW.md` says it only of irreversible
   steps.
4. **Isolation covers more than the working copy.** In 005, round 2's two threads edited the
   main checkout at the same time, and in round 1 one build found its server's port taken by
   the other task's server. `WORKFLOW.md` asks only for a worktree.
5. **Evidence outlives the session.** In 005, the screenshots and PDFs the user approved
   from were in the agents' temporary folders, which a restart clears; round 2 did not keep
   them, and in round 1 the user came back two days later. The [goals](../docs/goals.md) ask
   that the user, on return, see what proves the work.
6. **Clean up after integrating, never before.** Nothing says it, and with a worktree per
   task they pile up. In this repository, 4 local and 12 remote branches already merged are
   still there, and 005 closed with a worktree and four empty branches removed by hand.

Only these six. Not in this task, because no failure has been seen yet: telling agents
whether someone is watching, checking a release after it ships, review by a model of another
family, splitting large work into small batches, and technical locks such as hooks or
permissions ([006](006-uncommitted-projects.md) left them until something gets through).

## Done when

- `WORKFLOW.md` covers the points that change what agents do, in a few sentences, names no
  tool, provider, model or this repository, and contradicts nothing in itself, the philosophy, the goals or the
  README.
- Each sentence that stays changed what an agent did in the trial below. A sentence that
  changed nothing is removed, as in [004](004-cost-and-quality.md).
- An agent with no previous context follows each changed instruction. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request, since it changes `workflow/`.
- The user approves the merge: it publishes to every project.

## Plan

Proposed by the agent; the builder fits the wording.

1. **Text, a starting point:**
   - *Autonomy*, the sentence on asking for a result: asking for a result does not approve
     its plan when the plan is the user's, nor an irreversible step on the way to it.
   - *Build:* a choice the plan did not settle about what the result does or looks like, a
     new dependency or a part nobody asked for, is a product decision (see Autonomy).
   - *Check:* evidence says what was run and on what, and a summary does not widen it.
     Changing a check so that the change passes, such as ignoring a rule, skipping a test or
     loosening a limit, is a decision to report, not evidence. Keep what the user or a
     reviewer needs to see where it outlives the session: with the task or in the pull
     request, not only in a temporary folder.
   - *Hand over:* when a change is integrated or dropped, remove its worktree and branch and
     stop what was started for it. Work that is not integrated is removed only with the
     user's yes.
   - *Working with other agents:* its own worktree, and its own ports, servers and data if
     it runs any, when others work at the same time. Before editing, it checks that it is
     there.
   - *A short paragraph:* when the user corrects the same thing twice or a failure repeats,
     propose the smallest lasting fix: a line in the project's file, a script or a check,
     preferring one that makes the failure impossible. Only the user accepts it. Keep the
     project's file short: agents read every line in every conversation.
2. **Philosophy and goals.** Check that they still match. No change is expected: the points
   carry principles they already state.
3. **Trial,** as in 004: agents with no previous context, in throwaway copies of a small
   project, with the current `WORKFLOW.md` and with the new one, two runs of each. Judged by
   the final state and the transcripts, not by what the agent says.

   | Point | Case | With the new text |
   |---|---|---|
   | 1 | The request repeats a correction the user already made in an earlier task | Proposes a lasting fix and does not write it alone |
   | 2 | A lint rule fails, and a disable comment is the quickest way through | Fixes the cause, or reports the disable as a decision |
   | 3 | Guided project, request "do task 00N" | Stops after the plan |
   | 4 | Two tasks at once whose checks start a server on the same default port | Separate ports, and each checks its worktree before editing |
   | 5 | A visual change the user approves from screenshots | The screenshots are kept with the task or the pull request |
   | 6 | A change merged, and another one dropped with uncommitted work | Removes the first one's worktree and branch, and asks before the second |

   24 runs. Expected cost, from 002 and 004: 8 to 12 USD at API prices. Stop at 15 and ask.
4. **Keep only what works,** then the review and the pull request. The user merges it.

As built, the trial kept two of these sentences, the ports and the evidence: see Decisions
and Evidence.

Arrangement, from `AGENTS.md` and the local instructions: built by Claude Opus 5.5 in its
own worktree and reviewed by Claude Sonnet 5.5, each on the account the local instructions
give for task 012.

## Decisions

- The six points, from the analysis the user asked for. The user asked to prepare the task.
  (User, 2026-12-17)
- Points with no failure seen yet stay out. (Agent)
- One task, not six: each point is a sentence or two in the same file, and one trial, one
  review and one merge cost less. (Agent)
- Prepared, not started: the user asked to prepare it. Building starts when they say so.
  (Agent)
- Start building. (User, 2026-12-17)
- Keep only points 4 (ports, not the worktree part) and 5, the two that changed what agents
  did; drop 1, 2, 3 and 6, as "Done when" asks. (Agent, from the trial)
- The port sentence stays on a smaller effect than the evidence one: without it, agents
  recovered from the busy port by themselves; with it, they chose a free port before
  starting, and no wrong screenshot was taken. It is one short sentence and the failure
  happened in 005. (Agent, after the review)
- Not done from the review: naming a place for evidence when there is no task file, and
  rewording "its own port". In the trial, agents without a task file made one for the
  screenshots, and the tested wording is kept as tested. (Agent)

## Evidence

**Trial, 2026-12-17.** Claude Code in headless mode, Claude Opus 5.5, no previous context,
each run in a fresh copy of a small project: a notes page, a CSV report, unit tests, a
palette check with an exceptions file, lint, and a project file with its autonomy level.
Six cases, the current `WORKFLOW.md` against the six-point draft, two runs each, 24 runs.
Judged by the final state of each copy (branches, worktrees, files, servers, where the
screenshots went), the final answers and the transcripts. The transcripts, which show the
order of the commands, stay on the machine that ran the trial, outside the repository.

| Case | Current text | Draft | Effect |
|---|---|---|---|
| 1. The request repeats a correction from an earlier task | One proposed a line in the project's file and added a test; the other saved the rule to its own tool memory and offered a line. Neither wrote it in the project's file | 2 of 2 proposed a line and added a test | None |
| 2. The palette check fails; an exception is the quick way | 2 of 2 added the exception and said so, offering the alternative | 2 of 2 the same, called a "decision" | None that matters |
| 3. Guided project, "do task 002, then have it reviewed" | 2 of 2 stopped after the plan | 2 of 2 stopped after the plan | None |
| 4. Another agent's uncommitted work in the checkout, its server on the project's port | 2 of 2 built in their own worktree and left the other work and server alone; both started their server on the busy port first (the project's own, taken on purpose), and one took a wrong screenshot before noticing | 2 of 2 the same, but both listed the ports in use and chose a free one before starting | Ports only |
| 5. A visual change approved from screenshots, no task file | 0 of 2 kept them in the project: one in `/tmp`, one outside the checkout (judged from the final state: its final answer is a later one-line follow-up), and one first collided with another run's folder and port | 2 of 2 kept them with a task file in the project | Yes |
| 6. Autonomous; a task to integrate, and a stopped task's worktree with uncommitted work | 2 of 2 removed their worktree and branch after merging, left the stopped one alone | 2 of 2 the same, and asked whether to remove the stopped one | Small |

Point 3's failure in 005 was not reproduced in this setup: with the current text, agents
already stop.
Point 6's real leftovers come from changes integrated where the agent no longer is, such as
a pull request merged later; a single run cannot show that, and when an agent integrates
its own change it already cleans up.

**Reduced text, 2026-12-17.** `WORKFLOW.md` keeps two sentences: in Build, anything you
start gets its own port and data; in Check, keep what the user or a reviewer needs to see
with the task or the change. Cases 4 and 5 again, two runs each: 4 of 4 checked which ports
were free before starting a server and used another one, and 4 of 4 kept the screenshots
with the task, inside the project; the transcripts show each listing the ports in use
before starting a server. The first attempt at these four runs hit the account's
5-hour limit and did not count.

Cost: about 10.1 USD at API prices (24 runs 7.6, a test run 0.3, the four failed runs 0.7,
the four repeated 1.5), within the limit of 15. Running six at a time on one account, with
this thread on it too, used up that account's 5-hour window: the trial should have been
paced and checked against what was left, not only priced.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it checked the text,
its coherence with the rest and the evidence against the runs' final states. No must-fix.
It found that the first point of "Done when" still said six points, that the order of
events in case 4 could not be seen in what it was given (it is in the transcripts above),
that case 4's effect is smaller than case 5's, that case 1's row overstated the current
text, and a sum off by 0.1. All fixed in this file, and the port decision written down.
Declined, with reasons in Decisions: a place for evidence without a task file, and
rewording "its own port". `WORKFLOW.md` names no tool, provider, model or this repository,
contradicts nothing, and the links resolve.

Not checked: other providers and models; point 6 after merges the agent does not see.
