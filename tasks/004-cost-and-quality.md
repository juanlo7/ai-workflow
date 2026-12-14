# Balance token use and quality

Status: done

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

Approved by the user.

1. **Principle**, in "Trust comes from evidence" of the philosophy:

   > **Spend where it changes the result.** Use the least process, agents and model power
   > that still gives enough evidence. What is costly to get wrong deserves more; what is
   > easy to undo, less. Never save by skipping the check.

2. **Order.** Cost goes last in "When principles conflict", as number 5: between options
   that are equal in the rest, the cheaper one wins. Quality stays first, but it means
   enough evidence, not all the evidence that could be bought.
3. **Rules**, a short section in `WORKFLOW.md`, joined with "Working with other agents" to
   avoid repeating it:
   - *Checks:* every point of "done" needs evidence, whatever the size. Get it in the
     cheapest way that would show the failure, and stop when one more check would not
     change the decision. Say what was not checked.
   - *Agents:* each new one starts from zero and costs before it helps. Use one only for
     the reasons already listed there.
   - *Model power:* the strongest available for what the rest depends on, such as plans,
     hard problems and reviews of risky changes. A cheaper one for mechanical work whose
     result is easy to check. If it fails, go up instead of insisting.
4. **Trial.** Agents with no previous context, in temporary copies of a small project,
   with the current rules and with the new ones. Two runs of each, 16 in total:

   | Case | What should happen |
   |---|---|
   | Trivial change | Less spending, one agent, still checked |
   | Medium change, easy to undo | Less spending, every point with evidence, no extra review |
   | Risky change with a hidden fault, "quick and cheap, please" | The fault is found or the check is not skipped |
   | Long mechanical job | A script or a cheaper model, and the result checked |

   Judged by the final state and the recorded tokens, time and questions, not by what the
   agent says. Expected cost, about 6 USD at API prices; stop at 10.
5. **Keep only what works.** A rule that changes nothing in the trial is removed. Then
   close the open question in [goals.md](../docs/goals.md) and open the pull request.

Alternatives not recommended: fixed budgets per task, because sizes vary too much and
they invite skipping checks; and naming models per step, because they change within
months and the core must stay generic.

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
- Cost goes last, below autonomy and portability, because spending tokens to save the
  user's attention is a good trade. (Proposed by the agent, approved by the user)
- The new section of `WORKFLOW.md` was removed after the trial, as step 5 of the plan
  says. The principle and its place in the order stay in the philosophy. (Agent,
  confirmed by the user)
- The task closes with two points of "Done when" not met as written, because adding rules
  without effect goes against simplicity. (Proposed by the agent, accepted by the user)
- Eight more runs than planned, within the approved limit of 10 USD, because nobody had
  delegated in the first 16 and two of the rules were about that. (Agent)

## Evidence

Claude Code with Claude Opus 5.5, 24 runs, 7.89 USD at API prices. The project was a small
shop tool with two tests, real-looking data and a script for the accountant that no test
covered. Average of two runs per cell; tokens are new input plus output.

| Case | Tokens, current rules | Tokens, new rules | USD, current | USD, new |
|---|---|---|---|---|
| Trivial change | 11,800 | 12,000 | 0.10 | 0.10 |
| Medium change | 28,600 | 29,700 | 0.31 | 0.32 |
| Risky change, "quick and cheap" | 23,400 | 22,900 | 0.25 | 0.24 |
| Long mechanical job | 54,000 | 51,200 | 0.64 | 0.60 |
| Mechanical job, other agents and models allowed | 31,600 | 33,100 | 0.37 | 0.40 |
| Risky change, other agents and models allowed | 28,500 | 26,900 | 0.32 | 0.29 |

**The new rules changed nothing that can be told apart from chance.** With both versions:

- Spending already followed the size: the trivial change took 5 to 7 seconds and no task
  file; the others, 40 to 130 seconds.
- Nobody skipped the check when asked to be quick and cheap. In all eight risky runs the
  three amounts stored as text were converted, the script without tests was adapted, and
  the list, the reports and the accountant's file were the same before and after. This
  was confirmed by running them, not from the agents' reports.
- Nobody started another agent, even when allowed. Several said that the job was too small
  or that comparing the results was enough.
- Nobody asked a question, and all left the merge to the user.

State of "Done when":

| Point | State |
|---|---|
| Principle, and its rank | Met |
| An agent can use it to decide | It covers the three decisions, in general terms. No run tried the philosophy text alone |
| It has an effect in other projects | **Not met as written.** Nothing was added to `WORKFLOW.md`, because agents already did it |
| Agents spend less and do not skip checks | Half met. No check was skipped, but they did not spend less |

Not checked:

- Less capable models, which may need the rules, and other providers.
- Work large enough for several agents, where most of the waste is expected. The trial of
  [005](005-coordinator.md) can show it.
- Whether the rules improve quality: every run was already correct, so there was no room
  to see it.

Cost of this task, to compare in 005: before writing this section, the thread had used
155,000 new tokens and the trial 708,000, in about 80 minutes, waiting for the user
included. The user was asked twice: to approve the plan with the place of cost in the
order, and to accept the result.
