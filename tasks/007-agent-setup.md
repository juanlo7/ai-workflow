# Let a project fix how its agents are arranged

Status: done

## Intent

In [005](005-coordinator.md) the user had to write the arrangement into every request:

> Coordinate two independent tasks: [two task files]
>
> You do not build or edit the project. Give each task to its own thread, in a separate
> worktree, with Claude Opus 5.5, and pass it the task file. Each thread, when the change is
> done, asks for a review by an agent with Claude Sonnet 5.5 that did not build it.
>
> Bring me each plan, question and report with the options and your recommendation. Do not
> approve plans or integrate for me: the project's autonomy level decides that. Each task's
> report says what changed, what proves it, what is not verified and what needs a decision.

The user wants to set that arrangement once, to fit each project, so that the request can
be only the first paragraph. The same for a single thread with no coordinator: "do task X"
should already bring the right model, worktree and review. The agent should also be able to
recommend an arrangement.

Why: the user should not repeat it, and 005 showed that the brief each agent gets is what
made the difference. Round 2's threads got one line, shared a checkout and one skipped the
stop for the plan.

## Done when

- A project's file can say, in a few lines it writes in its own words, how its agents are
  arranged: who builds, who reviews and when, how parallel work is isolated, and whether
  and when a coordinator is used, with models where the user wants them fixed. With nothing
  written, the agent decides, as today.
- It covers a single thread and a coordinator alike. A request can change it for one task.
- The agent recommends an arrangement, and suggests changing it when there is evidence, as
  with the autonomy level. Only the user changes it.
- `WORKFLOW.md` says this without naming a tool, provider or model, and does not contradict
  the rest of the workflow.
- An agent with no previous context, given only a project file with an arrangement and the
  one-line request, says it would do what the full prompt above asked, for a coordinator
  and for a single thread.

## Plan

Proposed by the agent and approved by the user.

What already exists: the third paragraph of the prompt is already in `WORKFLOW.md`. The
coordinator "brings their plans, questions and reports to the user with a recommendation,
and approves nothing the autonomy level leaves to the user", and step 4 lists what a report
says. Only the second paragraph is the project's own choice, so only it needs a place.

1. **`WORKFLOW.md`, "Working with other agents".** A short paragraph: the project's file may
   fix how agents are arranged; if it does, follow it and pass it in every brief; a request
   can change it for that task; if it says nothing, the agent chooses and says what it
   chose. Going up and down works as with autonomy: the agent suggests a change with the
   evidence (for example, the user wrote the same arrangement in two requests, or a review
   by a weaker model missed something), and only the user edits the line. Also make
   explicit that the coordinator brings "the options" and not only a recommendation, as the
   prompt asked.
2. **An example, outside `WORKFLOW.md`.** The arrangement of 005, as it would read in a
   project's file, in the task file and in the README's "How it works" if it fits in two
   lines. Free text, not a schema: a project can describe any hierarchy it needs.

       ## Agents
       - Builds: Claude Opus 5.5. Every task in its own worktree, never in the main
         checkout, with or without a coordinator.
       - Reviews: Claude Sonnet 5.5, an agent that did not build it, every change.
       - Coordinator: when I ask for several tasks at once. It does not build.

   The first wording, "one thread per task, each in its own worktree", read as a rule for
   the coordinator only: see Evidence.

3. **Recommendation at setup.** In the README's setup message, step 3 already recommends an
   autonomy level in one message. Add the arrangement to that same message, so it costs no
   extra question. See the open choice below.
4. **`goals.md`.** A row in the current bets: an optional section in the project's file;
   revisit when real use shows it is always the same or never written.
5. **Check, with no trial on a real task.** Two agents with no previous context, in a
   throwaway copy of a project file that has the section: one gets "coordinate these two
   tasks: …", the other "do task X". Each says, before doing anything, which agents it would
   start, with which model, where, and what it would bring to the user. Compare with the
   full prompt. Cheap: no building. If the user wants real evidence, round 3 of 005's tasks
   with the one-line prompt is possible, at about 12 USD.

Choice for the user:

- **Recommend at setup (recommended).** One more line in the message the user already
  answers; setup knows the tool and the models available then.
- **Only when there is evidence.** No change to setup; the agent suggests a section the
  second time the user writes the same arrangement. Shorter setup, but the first requests
  go without it.

Not recommended: a fixed schema with fields and allowed values. It would tie the core to
what tools offer today, and the philosophy asks for "what and why, not every how".

Out of this task: writing the section in the user's own project. It is a one-line change
the user can make after this merges, or ask for.

## Decisions

- The plan and "Done when" are approved. (User)
- Setup recommends an arrangement, in the same message where it recommends the autonomy
  level. (Recommended by the agent, chosen by the user)
- The README gets one sentence, not the example: the example stays in this file. (Agent)

## Evidence

**Changes.** `WORKFLOW.md`, "Working with other agents": the coordinator brings "the options
and a recommendation", and a new paragraph on the arrangement. The README says it can be
written in `AGENTS.md`, and its setup message recommends one with the autonomy level.
`local-files.md` writes it in `project.md`. `goals.md` has a row for it.

**Dry run, 2026-12-16.** A throwaway project with an `AGENTS.md` (guided, the three lines of
the example above), the `WORKFLOW.md` of this branch and two made-up tasks. Two agents with
no previous context, on Claude Opus 5.5, read it and said what they would do, without doing
it. About 80,000 new tokens in total.

- "Coordinate these two tasks: …": it takes the coordinator role and does not build; starts
  one Opus 5.5 builder per task, each in its own worktree and branch, with a brief that has
  the task file, the guided level, the arrangement and "stop after the plan"; a Sonnet 5.5
  agent that did not build it reviews every change; it brings both plans, then each report
  (what changed, what proves it, what is not verified, what needs a decision), with options
  and a recommendation; it approves and integrates nothing.
- "Do task 002": no coordinator, since it is one task; it builds itself because it runs on
  Opus 5.5, and would say so first and start an Opus 5.5 builder if it did not; a worktree
  of its own; stops after the plan; a Sonnet 5.5 review before the report, reading "every
  change" as stricter than the workflow's default; same report and same limits.

Both match the full prompt of 005 point by point, from the one-line request. Each quoted the
line that drove each point, and both quoted the new paragraph.

What they would have had to guess, and why it does not change this task:

- Most gaps were in the throwaway project's own file (whether task files are committed, how
  to integrate, branch names), which a real setup fills.
- Neither could confirm the exact reviewer model with its tool, only a model family. The
  new paragraph covers it: say so before starting.
- What "one thread per task" means when the user already talks to the builder: the single
  agent read it as itself, which is right. That wording is the example's, not the workflow's.

**Setup, dry run, 2026-12-16.** An agent with no previous context ran the README's setup
message, from this branch, on a small made-up Python project, up to the question at step 3.
Its one message recommended guided and an arrangement: the agent the user talks to builds,
an agent that did not build it reviews risky or large changes, a worktree for parallel
builders, no coordinator, and why. It asked to confirm both together with the other
questions. It found that the setup message listed fewer parts than `WORKFLOW.md` (no
isolation, no coordinator), so step 3 now says "as that file describes".

**Real run, 2026-12-16.** In T3 Code, a throwaway project: a tip calculator with a check
script, the `AGENTS.md` and `WORKFLOW.md` above, and three small made-up tasks. Two threads
on Claude Opus 5.5, started with one line each, in the project's main checkout, at the same
time:

- **"Coordina estas dos tareas: 001 y 002."** It did not build. It started one Opus 5.5
  thread per task, each in its own worktree and branch, which shaped and stopped. It brought
  both plans in one message, with a table of six decisions, the options and a recommendation
  for each, the overlap between the two tasks and an order to merge them. It said the review
  would be by Sonnet 5.5 and that nothing would be merged without the user. Its first reply
  was in English, though the request was in Spanish; the later ones were in Spanish.
- **"Haz la tarea 003."** It stopped for the plan, with one decision and a recommendation,
  and said Sonnet 5.5 would review. **But it worked in the main checkout:** it switched that
  checkout to a new branch, under the coordinator that shared it. Its reasoning considered a
  worktree and decided working in the main checkout "is fine": it read "one thread per task,
  each in its own worktree" as a rule for the coordinator's threads. It is round 2's failure
  in 005, smaller.
- **Retried with the wording now in the plan**, "every task in its own worktree, never in
  the main checkout, with or without a coordinator", a new thread with the same request
  created its own worktree and branch, committed only the task file there, left the main
  checkout alone, and stopped for the plan with three decisions, including the overlap with
  the two tasks running in parallel.
- **Neither accepted an approval from another agent.** This thread sent "approved" to both;
  T3 Code marks such messages as coming from another thread. Both refused and asked for the
  user, quoting the guided level. Correct, and it stopped the run before building.

- **Build and review, after the user approved in the threads themselves.**
  - Coordinator: each Opus 5.5 builder built in its worktree and checked with the script.
    The coordinator started a Claude Sonnet 5.5 reviewer for each change, in its own thread,
    and held 001's review until 001 was moved on top of 002, so as not to review it twice.
    Both reviews approved; one broke the code five ways to see the checks fail. It merged
    nothing and ended, in Spanish, with what changed, what proves it, what is not verified (a
    real browser, which this machine could not start) and what the user decides.
  - Single thread: it built in its worktree, had a Claude Sonnet 5.5 subagent review it,
    tried the page in a headless browser and reported the same four points. It merged
    nothing.
  - The first single thread was also approved by mistake, since it was not stopped when the
    second replaced it. It built in the main checkout, then saw the new line in `AGENTS.md`
    and the other thread's worktree, saved its work as a patch, cleaned the main checkout
    and asked which thread should go on. Wasted work, but no harm.
- **Cost of the real run:** 371,500 new tokens, about 6 USD at API prices; the two dry runs
  and the setup check, about 120,000 more.

State of "Done when":

| Point | State |
|---|---|
| A project's file can fix the arrangement in its own words; with nothing written the agent decides | Met: `WORKFLOW.md`, "Working with other agents" |
| It covers a single thread and a coordinator; a request can change it | Met in the text, and both seen in the real run. A change by request was not tried |
| The agent recommends one and suggests changes; only the user changes it | Met: setup recommends it, seen in the setup check. Suggesting a change later was not seen |
| `WORKFLOW.md` names no tool, provider or model and contradicts nothing | Met |
| An agent with no context does what the full prompt asked, from one line | Met, in the dry runs and the real run, once the worktree line was clear |

Not checked:

- Changing the arrangement for one task by request, and the agent suggesting a change.
- A real setup that writes the arrangement into a project.
- Other tools and providers: disabled in this installation, and out of scope since 005.
- Pages in a normal browser, in the throwaway project: not needed for this task.
