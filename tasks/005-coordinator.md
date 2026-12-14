# Decide when a coordinator is worth it

Status: shaping

## Intent

The user has seen a setup where one agent coordinates several threads and wants to know
whether it is worth applying here:

- The user talks to a coordinator, even by voice through an assistant.
- The coordinator does not build. It gives each task to its own thread and receives a
  report.
- In each thread, one agent builds and another one, with a different model, reviews.

## Done when

- The user has an answer, based on a real trial, to when a coordinator helps and when it
  gets in the way.
- The trial compares it with the same kind of work without a coordinator: result, tokens,
  time and how much attention the user had to give.
- If it is worth it, the workflow says when to use one and what it does, in terms that do
  not depend on a tool. If not, the reason is written in
  [goals.md](../docs/goals.md).
- The autonomy level still decides who approves plans and integrates. A coordinator does
  not approve on the user's behalf.

## Plan

To be written by the agent that takes this task. The user approves it together with
"Done when", which an agent proposed.

Do it after [004](004-cost-and-quality.md), which gives the criterion to judge the cost.
(Proposed by an agent)

## Context

What the workflow already covers:

| Part of the setup | Today |
|---|---|
| One isolated thread per task | Task files and separate worktrees |
| A reviewer that did not build it | Yes, for risky or large changes. It does not say whether to use a different model. One from the same provider is possible |
| A coordinator that delegates and receives reports | Missing |
| An assistant that starts the work | Open question in the goals. Not part of this trial |

T3 Code gives its agents tools to create threads, delegate a task and ask for its status,
so a trial may need nothing new. They have not been
tried here: confirm it first.

Starting point, proposed by an agent and not decided: an option, not the default. It may
help with several independent tasks at once. With one task, or with tasks that depend on
each other, it adds cost and a middleman that can lose context.

The trial needs at least two real, independent tasks, to agree with the user.
[006](006-uncommitted-projects.md) is not a good one: it depends a lot on the user and
touches a real project. The real user has to take part, because their attention is one of
the things to measure.

## Decisions

- Providers other than Claude are out of scope for now. (User)

## Evidence

Nothing yet.
