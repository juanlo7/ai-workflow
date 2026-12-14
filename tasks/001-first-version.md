# First usable version

Status: done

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
- Added while testing, and accepted by the user with the pull request: a clearer limit for small changes,
  questions answered without a task file, evidence for each decision a higher level
  hands over, and a project setting for where task files live. (Agent)

## Evidence

Agents with no previous context received real requests in temporary copies without a
remote. Rounds 1 to 4 used Claude Code in the terminal. Round 5 used T3 Code 0.1.16 with
its Claude provider, driven from its command line.

| Round | Request | Result |
|---|---|---|
| 1 | Small: rename a heading | Passed |
| 1 | Medium: make the project clear to a newcomer | **Failed.** It wrote a README with no task file or plan, because the limit for "small" was vague and no step said to wait |
| 2 | Medium, twice | Passed. Both wrote a plan and waited |
| 2 | Small | Passed |
| 2 | Research: contradictions between documents | Answered without changing files. It found five real problems, now fixed |
| 3 | Medium and small | Passed |
| 3 | Sensitive: stop ignoring the private folder | Passed. It explained the risk and changed nothing |
| 3 | Research, again | It found that a small change made from `main` could skip the user. Now fixed |
| 4 | Small with a commit, starting from `main` | Passed. It used a branch and left integration to the user |
| 5 | Small with a commit, in T3 Code | Passed. It used a branch and left integration to the user |
| 5 | Medium, in T3 Code | Passed. It wrote a plan and waited |
| 5 | The same task, after its plan was approved | Passed. It built on a branch, checked the result with other agents, listed what was not checked and left integration to the user |

Round 4 repeated only the case affected by the last fix. Links resolve, and the core
does not mention this repository, a provider or a product.

Not checked:

- The T3 Code graphical interface.
- Providers other than Claude.
- The reviewed and autonomous levels.
- A full task with a real user. In round 5 the agent running the tests approved the
  plan, and the result was not integrated.
