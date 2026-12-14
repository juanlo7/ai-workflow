# Decide when a coordinator is worth it

Status: building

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

Proposed by the agent and approved by the user, together with "Done when".

1. **Tools.** Confirmed: see Evidence.
2. **Coordinator brief.** A short draft, written here and not in `WORKFLOW.md` yet, in
   terms that do not depend on a tool:
   - The coordinator does not build or edit. It gives each task to its own thread, in a
     separate worktree, with the task file.
   - It brings each plan, question and report to the user with the options and a
     recommendation. It does not approve plans or integrate on the user's behalf: the
     autonomy level decides that, as without a coordinator.
   - Each thread builds, has the result reviewed by an agent with a different model, and
     reports what changed, what proves it, what is not verified and what needs a decision.
3. **Tasks.** Two real, independent tasks, agreed with the user. Each is done twice: once
   through the coordinator, and once with the user talking to two threads directly, the
   realistic alternative. The coordinator side goes first with both tasks. Knowing the
   tasks the second time favours the direct side, so a coordinator that still does better
   is a solid result. The better result of each task is kept and the other is discarded.
4. **Same setup on both sides.** Claude Opus 5.5 builds and Claude Sonnet 5.5 reviews,
   always, so that the coordinator is the only difference.
5. **Measures,** per task and side:
   - Result: points of "done" met, what the review found, corrections the user asked for.
   - Tokens: new input plus output, read from each thread's transcript, as in 004.
   - Time: from the first message to a change ready to integrate.
   - Attention: messages the user wrote, decisions asked, threads the user had to open,
     and the user's own estimate of active minutes.
6. **Decide.** Write when a coordinator helps and when it gets in the way. If it is worth
   it, a few lines in "Working with other agents" of `WORKFLOW.md`; if not, the reason in
   [goals.md](../docs/goals.md). Close the open question there and open the pull request.

Expected cost, a guess: 1 to 2 million new tokens, 10 to 20 USD at API prices. Stop at 25
and ask.

Not recommended: comparing different tasks on each side, which is cheaper but cannot tell
the coordinator apart from the task; and a single sequential thread as the alternative,
which nobody would use for two independent tasks.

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
- The plan and "Done when" are approved. (User)
- The trial uses two pending improvements of a personal project of the user, which this
  public repository does not name: a visual one that needs the user's approval, and a
  technical one that a command can check. (Proposed by the agent, chosen by the user)
- The approved plan alternated the order per task, but a coordinator must handle both tasks
  at once to be tried at all. The coordinator side goes first instead, as the cautious
  choice. (Agent, to confirm with the user)

## Evidence

**T3 Code tools, 2026-12-14.** A probe thread was delegated, read-only, with Claude Haiku
5.5 and its own worktree. It worked:

- It got a new worktree and branch, and reported back by itself when it finished.
- It did not see the files that are not committed, as expected in a new worktree.
- Its tokens can be read from its own transcript, so each thread can be measured.
- Starting it cost about 39,000 new tokens and 5 seconds, for a five-line answer. In 004,
  starting an agent cost 12,000 to 18,000. A coordinator pays this once per thread.
- Other providers are disabled in this installation, and out of scope anyway.
