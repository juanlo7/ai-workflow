# Guard against the failures seen in practice

Status: waiting for user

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

- `WORKFLOW.md` covers the six points in a few sentences, names no tool, provider, model or
  this repository, and contradicts nothing in itself, the philosophy, the goals or the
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

## Evidence

Nothing built yet. Sources: the Evidence of [005](005-coordinator.md), and this
repository's branches on 2026-12-17 (`git branch --merged main`, `git branch -r`).
