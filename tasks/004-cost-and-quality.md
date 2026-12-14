# Balance token use and quality

Status: shaping

## Intent

The user wants the philosophy to say how the workflow balances the tokens it uses and the
quality it gets. Today it does not mention cost at all.

## Done when

- [philosophy.md](../docs/philosophy.md) has a principle about it, and it is clear how it
  ranks against the rest in "When principles conflict".
- An agent can use it to decide how much to check, when to use more agents and how
  powerful a model needs to be.
- It also has an effect in other projects. They copy only
  [WORKFLOW.md](../workflow/WORKFLOW.md), not the philosophy, so that file needs at least
  what an agent must do differently.
- Agents with no previous context have tried it: they spend less where it does not matter
  and do not skip checks where it does.

## Plan

To be written by the agent that takes this task. The user approves it together with
"Done when", which an agent proposed.

Note the tokens, the time and how often the user was asked. [005](005-coordinator.md)
needs them to compare.

## Context

What our own tests cost, with Claude Code and Claude Opus 5.5. They are small tests with
one model: use them as context, not as limits.

- The 21 runs of [002](002-test-remaining.md) cost the equivalent of 7.83 USD at API
  prices, about 0.37 USD each. The smallest was 0.13 and the largest 0.67.
- Starting an agent takes 12,000 to 18,000 new tokens before it does much.
- In [003](003-readme.md), the six test agents used about 2.5 times the new tokens of the
  thread that wrote the README.
- Those tests paid off. They found that an agent would publish a release that cannot be
  withdrawn without asking, in a pretend production, and two gaps in the README.

Starting point, proposed by an agent and not decided: spend where it changes the result.
Use the least process, agents and model power that still gives enough evidence, and never
save by skipping the check. Verifiable quality would stay first in the order.

## Decisions

- The philosophy must cover this balance. (User)

## Evidence

Nothing yet.
