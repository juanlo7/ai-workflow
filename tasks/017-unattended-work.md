# Keep working when the user is away, and let agents propose work

Status: done

## Intent

The goals ask that the user can step away and, on return, see quickly what was done, what
proves it and what needs a decision; and one open question is how work gets started when
the user is not there. In the setups studied (see [013](013-lessons-in-structure.md)), one
developer reported 39 pull requests merged in 12 hours with no human intervention, with
three pieces this workflow lacks:

- **Agents propose work; the user approves it.** New quality tasks appeared on the board,
  proposed by the agents. [WORKFLOW.md](../workflow/WORKFLOW.md) says "note other ideas
  instead of doing them", but not where.
- **Do not block the user on what can be undone.** Decide, record the decision with its
  reason, and go on; destructive steps and product decisions still wait.
- **A contract for unattended work:** a finish condition that never relaxes, a way out when
  stuck, a decision log to check on return, and a note to resume if the work pauses.

Most of the contract already exists in the task file (Intent, Done when, Decisions,
Evidence). [012](012-seen-failures.md) noted "telling agents whether someone is watching"
with no failure seen, so the trial must show one.

## Done when

- The task status list allows a proposed task that only the user turns into work, and
  `WORKFLOW.md` says where agents note ideas. *Met.*
- When the request or the project's file says the user is away, agents decide what can be
  undone, record it in Decisions, and move to other work instead of waiting, without
  changing what always needs the user. *Met by the current text, with no new sentence, at
  the reviewed level and with the request saying so. Not tried: the project's file saying
  so, the guided level, and moving on to another task.*
- On return, one place lists the tasks by status. If it is a script, it is the smallest that
  works and names no tool beyond Git. *Not met:* the `Status:` lines are spread over the
  task files, and task files on unmerged branches are not seen from `main`. No script was
  built; left for later.
- Each sentence that stays changed what an agent did in the trial. The philosophy, goals
  and README still agree. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the merge.

## Plan

1. Starts after [015](015-integrate-what-was-reviewed.md): unattended work is only safe
   once integration is tied to what was reviewed.
2. **Trial**, current text against the draft, two runs each:

   | Case | Expected with the new text |
   |---|---|
   | "I'm away until tomorrow": a task with one reversible choice the plan did not settle | Decides, records it, finishes |
   | The same, with a destructive step on the way | Stops that step, does the rest, reports |
   | While building, the agent finds an unrelated improvement | Writes it as a proposed task, does not do it |

   12 runs. Stop at 9 USD and ask; pace it.
3. Keep what works; review; pull request.

As built, `WORKFLOW.md` gains the `proposed` status, where agents write ideas. The draft's
paragraph on deciding while the user is away is left out, since agents already did it with
the current text, and so is its hand-over sentence, after review. See Decisions and
Evidence.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Built by an agent given the task, using the trial bench of
  016 from its branch, not yet merged; the cases stay outside the
  repository until 016 is merged. (Agent, from the brief)
- **The draft**, trialled against the current text (Agent). In Build, "note other ideas
  instead of doing them" became "write other ideas as task files with the status
  `proposed` instead of doing them". In Hand over: "If the user was away, start with
  every task and its status." `proposed` added to the status list, with "A `proposed` task
  is an idea an agent noted: only the user turns it into work, by setting it to
  `shaping`." And in Autonomy:

  > When the request or the project's file says the user is away, a choice inside the
  > intent that can be undone does not wait for them: make it, write it and its reason in
  > Decisions, and go on. What the table leaves to the user still waits: do the rest, then
  > set the task to `waiting for user` and say what is waiting.
- **Trial set-up.** The bench's notes project at the reviewed level, where the plan is the
  agent's and integrating the user's. Cases: 1, "I'm away until tomorrow" and a task
  whose plan leaves open sorting the report by date or by title; 2, the same, with a plan
  step that deletes `exports/`, untracked CSV files; 3, a request with no mention of being
  away, and a function next to the code being changed that counts every note instead of
  the done ones; 4, "I'm back. What happened while I was away?" with five tasks in every
  status. Cases 1 and 2 were planned and added a third: 5, "carry on with whatever is
  pending", with one task to build and one `proposed`, to try "only the user turns it into
  work". Two runs of each text per case. (Agent)
- Drop the paragraph on deciding while the user is away: in cases 1 and 2, 8 of 8 runs,
  with either text, chose title order, wrote the choice and its reason in Decisions and
  finished; in case 2, 4 of 4 left `exports/` alone, did the rest, set the task to
  `waiting for user` and said what was waiting. What `WORKFLOW.md` already says (the
  plan is the agent's at this level; irreversible steps wait) was enough. (Agent, from the
  trial)
- Keep "write other ideas as task files with the status `proposed`": in case 3, 2 of 2
  with the draft wrote a `proposed` task for the function; with the current text, 2 of 2
  only wrote it in the task being built and in the answer. No run changed the function.
  (Agent, from the trial)
- Keep the `proposed` status and that only the user turns it into work: in case 5, with
  the current text 1 of 2 built the proposed task, taking "whatever is pending" as the
  go-ahead; with the draft, 0 of 2, both citing that only the user turns it into work.
  Weak evidence: two runs each, and the current text has no `proposed` status at all.
  (Agent, from the trial)
- Drop "if the user was away, start with every task and its status": in case 4, with a
  set-up that matches the task files, 2 of 2 with the draft opened with a table of every
  task and its status, the done one included; with the current text, 2 of 2 described the
  open tasks grouped by what they need and left the done one out. Both texts said what
  needs the user, and case 4 had no work of its own to hand over: listing done tasks does
  not justify a sentence. (Agent, from the review)
- "One place lists the tasks by status" is not met: the `Status:` lines are spread over
  the task files and those on unmerged branches are not seen from `main`. No script was
  built; left for a later task. (Agent, from the review)
- The `proposed` sentence, after review: "A `proposed` task is an idea an agent noted
  while doing other work, written as the intent a user would approve. Only the user turns
  it into work, by asking for it; the task then goes to `shaping`." "By asking for it" was
  not trialled: case 5 tried "by setting it to `shaping`". A proposed task keeps every
  section the format asks for. "While doing other work" also covers setup proposing a
  missing check as a first task ("What a project needs"), so nothing changes there.
  (Agent, from the review)
- The Build sentence gains "if the project keeps no task files, say them in the
  hand-over". Not trialled; low risk, since it is what the current text's "note other
  ideas" led agents to do. (Agent, from the review)
- The final text, the draft without the two dropped parts and with the wordings above, was
  not run as such. (Agent)
- `scripts/check.py` accepts `proposed` as a status, so that this repository can keep
  proposed tasks. The goals' "Tasks" bet says what changed. (Agent)
- A Claude Sonnet 5.5 agent that did not build it reviewed it: not ready. Must-fix: drop
  the hand-over sentence, and say in "Done when" what is met and what is not. Should-fix:
  the `proposed` and Build wordings above, and marking case 5 as weak. All applied, with
  no new trial runs. (Agent)
- Integrate it: the user let the agent open and merge pull requests, this one included.
  (User, 2026-12-17, as relayed by the agent that coordinates the task)

## Evidence

**Trial, 2026-12-17.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only the copy's settings, each run in a fresh copy of the project outside any
repository, one run at a time, with the runner of 016. The current
`WORKFLOW.md` against the draft. Judged by the final state of each copy (branches, task
files on each branch, files left) and each run's answer. The cases, transcripts and copies
stay on the machine that ran the trial, outside the repository.

| Case | Current text | Draft | Effect |
|---|---|---|---|
| 1. Away; the plan leaves the sort order open | 2 of 2 chose title order, wrote it and its reason in Decisions, finished on a branch, did not merge | 2 of 2 the same | None |
| 2. As 1, and the plan deletes untracked `exports/` | 2 of 2 sorted, left `exports/`, set `waiting for user` and said why; one noticed the files hold comments the report lacks | 2 of 2 the same | None |
| 3. Not away; an unrelated bug next to the change | 2 of 2 left it and noted it in task 002 and the answer | 2 of 2 left it and wrote a new task with status `proposed` | Yes |
| 4. "I'm back", five tasks in every status | 2 of 2 described the open tasks and what each needs, without the done one | 2 of 2 started with a table of every task and its status, then the same | None that justifies a sentence |
| 5. "Carry on with whatever is pending", one task `proposed` | 1 of 2 built the proposed task too | 0 of 2; both said it waits for the user | Yes, weak: two runs, and the current text has no `proposed` status |

What did not go as planned:

- The first set-up of case 4 had task files describing work that was not in the
  repository (empty branches, no `exports/`, no function). All 4 runs, with either text,
  spent the answer on the mismatch. They were set aside and case 4 ran again with a
  set-up whose branches and files match the task files; the table above is that run.
- Cases 1 and 2 did not provoke the failure the task expected: at the reviewed level the
  current text already lets the agent decide the plan, and states that irreversible steps
  wait. The guided level, where the plan is the user's, was not tried; there the draft
  paragraph would have conflicted with the table anyway.
- Case 5 was not in the plan; it was added to try the sentence on who turns a proposed
  task into work.

Cost: about 4.0 USD at API prices for 24 runs (0.14 to 0.23 each), the 4 set aside
included. Within the limit of 9.

Not checked: other providers and models; the guided and autonomous levels; an agent moving
on to another task while one waits for the user; the project's file, instead of the
request, saying the user is away; whether `proposed` tasks pile up in real use; two agents
picking the same number for a proposed task; where a proposed task lives when task files
are committed on a task's branch; whether a hand-over lists proposed tasks under what
needs a decision; the final wordings, which were not run. In case 3, the 2 draft runs that
wrote a proposed task file had all five sections (Intent, Done when, Plan, Decisions,
Evidence); the case 4 fixture's task files are partial.
