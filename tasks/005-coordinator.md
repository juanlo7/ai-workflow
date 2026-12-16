# Decide when a coordinator is worth it

Status: done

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
  choice. (Agent, confirmed by the user)
- A coordinator is an option, not the default: worth it for several independent tasks at
  once, not for one task or tasks that depend on each other. What helped most was the
  brief it gave each agent, so `WORKFLOW.md` asks for that brief whoever starts the agent.
  (Proposed by the agent, approved by the user)
- In the project, round 1's version of both tasks is kept and round 2's is discarded. Before
  merging, round 1's detector ignore also covers the built pages, and its pull request says
  so. (User)

## Evidence

**T3 Code tools, 2026-12-14.** A probe thread was delegated, read-only, with Claude Haiku
5.5 and its own worktree. It worked:

- It got a new worktree and branch, and reported back by itself when it finished.
- It did not see the files that are not committed, as expected in a new worktree.
- Its tokens can be read from its own transcript, so each thread can be measured.
- Starting it cost about 39,000 new tokens and 5 seconds, for a five-line answer. In 004,
  starting an agent cost 12,000 to 18,000. A coordinator pays this once per thread.
- Other providers are disabled in this installation, and out of scope anyway.

**Round 1, through the coordinator, 2026-12-14 to 2026-12-16.** Task A is a layout change
the user has to approve by eye; task B makes a printed page embed real fonts, which a
command can check. Guided autonomy. Measured from the transcripts; cost at API prices,
assuming cache writes at 1.25 times the input price.

| Thread | Model | New tokens | USD |
|---|---|---|---|
| Coordinator | Opus 5.5 | 192,900 | 2.00 |
| Task A, build | Opus 5.5 | 295,100 | 3.89 |
| Task A, review | Sonnet 5.5 | 78,800 | 0.26 |
| Task B, build | Opus 5.5 | 371,800 | 5.76 |
| Task B, review | Sonnet 5.5 | 65,000 | 0.21 |
| Total | | 1,003,600 | 12.12 |

The coordinator was 19 % of the tokens and 17 % of the cost.

Time, without the two days the user was away between the plans and the approval:

- Plans: both ready 8 minutes after the first message (A in 6, B in 7).
- Build, check and review: A in 14 minutes, B in 31, at the same time.
- From the user's approval to both changes ready: 32 minutes.

Attention:

- The user wrote 6 messages, all to the coordinator: the request, one approval for both plans
  (a choice of option for A, a plan and three questions for B), one approval of A's look and
  an edge case, one choice for B, and two requests to commit and open the pull request. The
  user did not write in any other thread.
- Each report came with the options, a recommendation and the screenshots inline. The user
  answered the two final reports 40 and 24 seconds after they arrived, choosing the
  recommendation each time.
- The user's own estimate of active minutes: pending.

What the coordinator did:

- It did not edit the project. It gave each task to a thread in its own worktree, carried
  every plan and question with options and a recommendation, and approved nothing itself.
- It read each diff and checked it against the thread's report before passing it on.
- When asked, it committed, opened the two pull requests and wrote a task file for a new
  problem that B found. Doing that through a thread would have cost another start.

Result, checked again by this thread on the committed branches, not taken from the reports:

- Typecheck, lint and build pass on both.
- A: only the three short works change, and only from 1024 px, in two languages and four
  widths; they now fill their row; no horizontal overflow; nothing changes on a phone.
- B: a headless print embeds 4 TrueType fonts instead of 12 Type 3 ones in all three
  languages, with the same number of pages and identical extracted text. The screen
  downloads the same fonts as before.
- B meets "no Type 3" only for prints started with the keyboard shortcut; a print from the
  browser menu stays as before. The thread found this in a real browser and the user
  accepted it.
- **One wrong claim got through.** B's report, the coordinator's summary and the pull
  request say that the design detector returns nothing. It does for the source files, where
  B ran it, but on the built pages it warns about the new print font in all three. B's task
  file gave the scope; its final report dropped it, and neither the review nor the
  coordinator noticed. Not a middleman loss: the builder's own report was already wrong.
- Reviews found small things in both (a 2 to 7 px misalignment in A, four minor points in B)
  and nothing blocking.

Not checked in round 1: Lighthouse, printing in other browsers, real devices.

**Round 2, directly, 2026-12-16.** The same two tasks, reset to their first version, in two
threads the user started with one line each. The user was present throughout.

| Thread | Model | New tokens | USD |
|---|---|---|---|
| Task A, build | Opus 5.5 | 194,400 | 3.01 |
| Task A, review | Sonnet 5.5 | 93,900 | 0.42 |
| Task B, build | Opus 5.5 | 172,900 | 2.56 |
| Task B, review | Sonnet 5.5 | 74,400 | 0.37 |
| Total | | 535,700 | 6.35 |

- Time: A took 16 minutes and B 19, from the first message to the report, at the same time.
- Attention: two messages and one click so far. A asked for its plan to be approved; B did
  not. Each thread still asks the user to choose between its version and round 1's.
- Result, checked again by this thread: both meet "Done when". A chose the option that
  round 1 advised against: short works side by side in pairs. B prints with no Type 3 font,
  identical text, the same screen downloads, and the design detector is clean on the source
  and on the built pages.

What went wrong on this side:

- **Both threads opened in the main checkout,** not in a worktree of their own, and edited
  it at the same time. A saw B's changes, switched branches in that checkout, which carried
  B's work along, then moved itself to a new worktree. Nothing was lost, but B's change is
  now uncommitted on the main branch of the checkout, with an empty branch beside it. The
  project's default for new threads was not set to a worktree: a gap in this trial's setup.
- **B did not stop for the plan,** although the project is guided. It also decided by
  itself something round 1 asked the user about: the shortcut to print now waits up to
  3 seconds for the fonts before the dialog opens.
- B did not try a real print in a browser window, as round 1 did. It claims that round 1's
  version would print Type 3 on a slow first visit; round 1 tested that case in a real
  browser and got no Type 3. Not settled.

Why the two sides behaved differently: the coordinator did not pass on the user's line. It
wrote each thread a full brief: its own worktree and port, "stop after the plan, the level
is guided", the task file, the project's rules and a note of the user's design taste. The
direct threads got one line. Most of what the coordinator added came from that brief, which
the user, or the workflow, could give without a coordinator.

**Comparison**

| | Coordinator | Directly |
|---|---|---|
| New tokens | 1,003,600 | 535,700 |
| USD | 12.12 | 6.35 |
| Agent time to both ready | 8 + 32 min | 19 min |
| User inputs to get there | 6, in one place | 3, in two threads, decisions still open |
| Plans approved by the user | Both | One of two |
| Isolation | Each in its own worktree | Shared checkout, collision |
| Wrong claims that got through | One (detector) | None found |

The coordinator itself was only 19 % of its side. Most of the difference came from the
threads: a stop for the plan, a resume two days later with the cache gone, and a real
browser check in B. The trial cost 18.47 USD in total, within the approved limit.

The user estimated the same active time for both rounds, without a number. Round 2 still
had its open decisions when they said so: which version to keep, and the cleanup.

**Closing, 2026-12-16.**

- In the project: round 2's changes, its worktree and four empty branches were removed,
  after saving its diffs outside the project. Round 1's task files are back, and the task
  file that round 1 created for a new problem too. Round 1's detector ignore now also covers
  the built pages: the detector returns nothing on the source and on the three built pages.
- In this repository: a paragraph in "Working with other agents" of `WORKFLOW.md`, which
  also replaces two sentences it repeated, and a row in the current bets of `goals.md`
  instead of the open question.

State of "Done when":

| Point | State |
|---|---|
| An answer based on a real trial | Met: in Decisions, from the two rounds above |
| Compared on result, tokens, time and attention | Met, with attention measured by messages, not minutes: the user's estimate has no number |
| The workflow says when and what, without naming a tool | Met: `WORKFLOW.md`, "Working with other agents" |
| The autonomy level still decides; no approval on the user's behalf | Met in the trial: the coordinator approved nothing. The new paragraph says so |

Not checked:

- An agent with no previous context following the new paragraph. The closest evidence is
  round 1, where the coordinator worked from a brief of the same content.
- Other providers, a voice assistant in front of the coordinator, and more than two tasks.
- Whether a full brief alone, without a coordinator, removes round 2's problems. It is the
  likely cause, but it was not tried.

Cost of this task: the trial cost 18.47 USD. This thread, which planned it, checked both
rounds and wrote the result, used 452,600 new tokens, about 6.70 USD. In total about 25 USD,
the limit the plan set for the trial alone. The user was asked six times: to approve the
plan, to choose the tasks, to confirm the order, to run each round, and to choose the
result.
