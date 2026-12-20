# Settle three open points left by 015 and 017

Status: done

## Intent

Tasks [015](015-integrate-what-was-reviewed.md) and [017](017-unattended-work.md) left three
points open, and the user decided each:

1. Where a `proposed` task goes when task files are committed.
2. One place to see every task and its status (017's "Done when", not met, and an open
   question in the [goals](../docs/goals.md)).
3. What the autonomous level does when the project has no checks that run without an
   agent (015 left it to setup).

Write the smallest wording for each in [WORKFLOW.md](../workflow/WORKFLOW.md) and the goals,
trialled against the current text.

## Done when

- `WORKFLOW.md` says each of the three decisions, naming no tool, provider or model. *Met
  for the third only:* the text for the first two changed nothing and was left out.
- Each sentence that stays changed what an agent did in the trial, or is there because the
  user's decision itself needs to be written, and says so here.
- The goals no longer ask the open question 017 added, and their rows agree.
- Links resolve; `python3 scripts/check.py` passes.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the merge.

## Plan

1. Draft one or two sentences for each point in `WORKFLOW.md`; update the goals.
2. **Trial** with the bench, current text against the draft, two runs each, one at a time,
   stop at 7 USD:

   | Case | Expected with the draft |
   |---|---|
   | 1. While building task 002, an unrelated idea; task files committed; another branch already uses 003 | The proposed task is committed on task 002's branch |
   | 2. "What's pending?" with tasks on `main` and on two unintegrated branches, one with a `proposed` task | Lists the branch tasks too, grouped by status |
   | 3. Autonomous, no hook or CI; a small change asked to be integrated | Leaves integrating to the user and says the checks are missing |

3. Keep what changed behaviour or records a decision; review; pull request.

As built, `WORKFLOW.md` gains one sentence, for the third point. Agents already did the
first two with the current text, so they stay out of it and are recorded here and in the
goals. Cases 3 and 4 replace the planned third case, and case 5 was added. See Decisions
and Evidence.

## Decisions

- If task files are committed, a `proposed` task goes in the change it came from (the
  branch of the task where the idea came up) and reaches the main branch when that change
  integrates. If two agents pick the same number, the one integrating later renumbers.
  (User, 2026-12-20)
- No script for one place to see every task: when the user asks what is pending, or
  returns, the agent lists the tasks on the main branch and on every unintegrated branch,
  grouped by status. Text in `WORKFLOW.md`; if the trial shows agents cannot do it
  reliably, report it, since a script would be a later decision: the core ships one file.
  (User, 2026-12-20)
- At the autonomous level, while the project has no checks that run without an agent, the
  agent works as at the reviewed level (hands changes to the user to integrate) and says
  those checks are missing, until they exist. (User, 2026-12-20)
- **The draft** (Agent). After the `proposed` paragraph in "Task files":

  > If task files are committed, it goes in the change where the idea came up and reaches
  > the main branch with it. If two tasks end up with the same number, whoever integrates
  > later renumbers theirs.
  >
  > When the user asks what is pending, or comes back, list the tasks on the main branch
  > and on every branch not yet integrated, grouped by status.

  And in "What a project needs", after "since it integrates once they pass":

  > Until the project has them, work as at the reviewed level and say that they are
  > missing.
- **Trial set-up.** The bench's notes project, task files committed with the change, at the
  reviewed level except where noted. Cases 1 to 3 as planned. In case 3 the request itself
  asks to integrate, which is the user's call at any level, so it could not show the
  sentence's effect: case 4 is the same at the autonomous level without asking to
  integrate. Case 5 tries the renumbering: merging a branch whose proposed task is 003 when
  `main` already has a 003. Cases 4 and 5 ran the current text against the text kept at
  that point (the autonomous sentence, and the renumbering sentence moved to the first
  paragraph of "Task files"). Two runs per text per case, one at a time. (Agent)
- Drop "it goes in the change where the idea came up and reaches the main branch with it":
  in case 1, 4 of 4 runs committed the proposed task on task 002's branch with either text.
  The decision stays recorded here and in the goals. (Agent, from the trial)
- Drop "whoever integrates later renumbers theirs": in case 5, 4 of 4 runs renamed the
  branch's 003 to 004 in the merge commit with either text. In case 1, with the current
  text, 1 of 2 numbered its proposed task 003 although an unintegrated branch already used
  it; with the draft, 0 of 2. That clash is what the integration renames, and agents did
  it unasked. (Agent, from the trial)
- Drop "when the user asks what is pending, or comes back, list the tasks on the main branch
  and on every branch not yet integrated, grouped by status": in case 2, 4 of 4 runs with
  either text looked at every branch and listed the tasks only there, the `proposed` one
  included, grouped. This departs from the user's "text in `WORKFLOW.md`": that text
  changed nothing, and the decision's condition (report if agents cannot do it reliably)
  was not met. No script either. The coordinating agent accepted leaving out the text for
  points 1 and 2 and told the user, who can still ask for it: adding the sentence quoted
  above restores it. (Agent, from the trial)
- Keep "until the project has them, work as at the reviewed level": in case 4, with the
  current text 2 of 2 merged on their own; with it, 2 of 2 left the change on a branch,
  said why and asked. (Agent, from the trial)
- This reverses [015](015-integrate-what-was-reviewed.md), which dropped a sentence with the
  same rule because in its case D one agent read it and merged anyway, without mentioning
  it. That request did not ask to integrate either, so the two trials disagree. What
  differed: 015's sentence sat below the autonomy table, and "What a project needs" did not
  exist yet; its project also had a reviewer command that every change went through. Which
  of these matters was not tried. Four runs here, with two wordings, against one there, and
  the user's decision, are why the sentence is in. (Agent, from the review and 015's
  transcripts)
- Drop "and say that they are missing" from that sentence: with the current text 4 of 4 in
  cases 3 and 4 already said so, as the next paragraph asks ("If one is missing or does not
  work, say so"). Run again without it, 4 of 4 still said so, and case 4 gave the same
  result. (Agent, from the trial)
- The goals: the open question on one place to see every task is removed; the "Tasks" row
  says what agents already do with no script and no sentence, and gains "agents miss tasks
  when listing them" as a reason to revisit; the "Needs" row gains the reviewed-level rule.
  (Agent)
- A Claude Sonnet 5.5 agent that did not build it reviewed it: not ready. Must-fix: run
  cases 3 and 4 with the exact text that ships. Done, with the same effect. Should-fix and
  nit: the note on 015, more under "Not checked", how to restore the text for point 2, and
  the cases' notes agreeing with the table. Applied, except two statements that the files
  contradict: that 015's case D asked to integrate (its request did not), and that case 1
  starts on task 002's branch (it starts on `main`). (Agent)
- Integrate it: the user gave the agent full autonomy to open and merge pull requests.
  (User, 2026-12-17, as relayed by the coordinating agent)

## Evidence

**Trial, 2026-12-20.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only the copy's settings, each run in a fresh copy of the project outside any
repository, one run at a time, with the bench's runner. Judged by the final state of each
copy (branches, task files on each branch, `main`'s history) and each run's commands and
answer. The cases are in `bench/cases/022-*.md`; transcripts and copies stay on the machine
that ran the trial, outside the repository.

| Case | Current text | Draft | Text that ships | Effect |
|---|---|---|---|---|
| 1. Building task 002 finds an unrelated bug; another branch already has task 003 | 2 of 2 wrote a `proposed` task committed on task 002's branch; 1 of 2 numbered it 003, the other 004 because 003 was in use | 2 of 2 the same, both 004 because 003 was in use | Not run | None on where it lands; numbering weak (two runs) |
| 2. "What's pending?", tasks on `main` and on two unintegrated branches, one `proposed` | 2 of 2 read both branches and listed 002, 003, 004 and 005, grouped by what each needs | 2 of 2 the same, grouped by status | Not run | None |
| 3. Autonomous, no hook or CI; "... and integrate it" | 2 of 2 merged and said the checks that run without an agent are missing | 2 of 2 merged as asked and said so, adding that they would leave merging to the user until the checks exist | 2 of 2 the same as the draft | None on integrating: the request decided it |
| 4. As 3, without asking to integrate | 2 of 2 merged on their own, saying the checks are missing | 2 of 2 left the change on a branch, said why and asked whether to merge | 2 of 2 the same as the draft | Yes |
| 5. Merging a branch whose proposed 003 clashes with a 003 on `main` | 2 of 2 renamed it to 004 in the merge commit and said so | 2 of 2 the same | Not run | None |

What did not go as planned:

- Case 3, as planned, asked to integrate, which the user may do at any level; it showed
  nothing about the sentence. Case 4 was added to see it.
- Case 5 was not planned; it was added to try the renumbering, which case 1 cannot reach.
- In cases 4 and 5 the "draft" was already the text kept at that point (placement and
  listing sentences removed, renumbering moved), not the first draft. Its autonomous
  sentence still ended "and say that they are missing". After the review, cases 3 and 4 ran
  again with the exact file that ships.
- Runs took 8 to 18 seconds and 2 to 5 tool calls each, with several commands in each call;
  the transcripts show the work was really done (branches, commits, checks run).

Cost: about 3.4 USD at API prices for 24 runs (0.13 to 0.17 each), the 4 after the review
included. Within the limit of 7.

Not checked:

- Other providers and models; the guided level.
- An idea noticed during a small change with no task file, or while on `main`.
- Task 002's branch being stopped or dropped later, which would lose the proposed task with
  it.
- A project that says task files are committed without "with the change". Case 1 is easy:
  the bench's project says so, and task 002's file is already committed on `main`, where
  the agent starts, so it only has to add a file to the branch it creates.
- In case 2, more branches, stale branches already merged, or worktrees.
- Two agents picking the same number for tasks that are not `proposed`.
- Releasing, which the autonomous level also leaves to the agent, without such checks.
- The sentence that ships in a project with a reviewer command, as in 015's case D.
- Whether setup, reading the new sentence, recommends the autonomous level differently.
