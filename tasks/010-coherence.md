# Promise only what the workflow does

Status: checking

## Intent

The user wants a first working version of this lightweight workflow that is coherent with
what it really offers to whoever uses it. Two parts:

- The philosophy says a project can choose a different order of principles. Nothing
  carries that to a project, so the sentence goes and the order becomes a bet in
  [goals.md](../docs/goals.md).
- Review the rest for other things that are supposed to apply but do not, and fix them.

What a project gets is [WORKFLOW.md](../workflow/WORKFLOW.md) and the setup message in the
[README](../README.md). The philosophy and the goals must not promise more than that.

## Done when

- The philosophy no longer says a project can change the order, and `goals.md` has it as a
  bet with a reason to revisit it.
- Each claim found in the audit below is either backed by what a project gets or reworded
  as an aim.
- The README says how to update a project to a new version.
- `WORKFLOW.md` and the setup message do not change.
- An agent with no previous context, repeating the audit on the new text, finds no claim
  that a project does not get. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request, since it changes the philosophy.

## Plan

Approved by the user. The audit compared every claim in the philosophy, the goals and the
README with `WORKFLOW.md` and the setup message.

| # | Claim | Where | What happens | Fix |
|---|---|---|---|---|
| 1 | A project can choose a different order of principles | philosophy | No project gets that sentence | Remove it; a bet row "Order of principles" in `goals.md` |
| 2 | It covers the whole cycle: shape, build, ship, maintain | philosophy, `goals.md` | `WORKFLOW.md` takes a request to a finished change and says who decides a release. Nothing covers maintaining | Say it as an aim; `goals.md` says what is covered today, and a bet row "Stages" |
| 3 | Each project adopts only the stages it needs | philosophy, `goals.md` | There is one flow, nothing to choose | Say what exists: work is sized first, and the project chooses its autonomy level and arrangement |
| 4 | A missing piece, such as a proactive assistant, is covered by something simpler | philosophy | Nothing proactive exists | Drop the example; keep "needs, not products", which holds |
| 5 | Easy to update without losing the project's settings | philosophy | The design allows it, but nothing says how | One line in the README, outside the setup message |
| 6 | The essentials work with different models | philosophy | Only tried with Claude | "are written to work with" |

Found coherent, and not changed: autonomy levels and approvals, evidence before done, task
files and their status, isolated parallel work, outside content as data, local files and AI
disclosure, and the bets on token cost and the coordinator. There are no skills or scripts,
which fits "few skills".

Arrangement, from `AGENTS.md` and the local instructions: built by Claude Opus 5.5 in its
own worktree and reviewed by Claude Sonnet 5.5, each on the account the local instructions
give for task 010.

## Decisions

- Remove the sentence on the order and keep it as a bet. (User)
- Add the update line to the README rather than calling updates an aim. (Proposed by the
  agent, approved by the user)
- `WORKFLOW.md` does not change: every gap was a promise elsewhere, not a missing rule.
  (Agent, in the approved plan)

## Evidence

Changes: `docs/philosophy.md` (introduction, "Any size", "Works with what is available",
"Not tied to a provider or environment", the end of "When principles conflict");
`docs/goals.md` ("Goal", two rows in "Current bets"); `README.md` (how to update, after the
setup message).

Not checked, and left as they are: going up or down a level of autonomy has never been
tried, and no project has been updated to a new version yet.
