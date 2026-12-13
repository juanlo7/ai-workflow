# First usable version

Status: checking

## Intent

Have the smallest version of the workflow that is worth using on this repository, so
that we find out what is missing by using it instead of designing everything first.

## Done when

- An agent with no previous context opens the repository and knows how to work.
- For a medium request, it creates a task file with a plan and waits for approval.
- For a small request, it makes the change without a task file and does not integrate
  it.
- The core does not mention this repository, a provider or a tool.

## Plan

One file with the common rules (`workflow/WORKFLOW.md`), one with what is specific to
this project (`AGENTS.md`) and one file per task. No skills, scripts, hooks or
predefined subagents until a real problem asks for them.

Setting up other projects is left for the next task.

## Decisions

- This repository starts at the guided level. (User)
- Commits made with an agent include its co-author line. (User)
- A project can start guided and end up fully autonomous. (User)
- A task can end in a report, and an agent stops when the same obstacle blocks it
  twice. (Proposed by the agent, approved by the user)
- Tasks are files in the repository, not issues, so they work in any environment.
  (Agent, approved with the plan)

## Evidence

Pending.
