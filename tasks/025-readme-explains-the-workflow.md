# A README that explains the workflow clearly to a person and to an agent

Status: done

## Intent

The user wants the README to explain, clearly and concisely, what the workflow is and how
it works, so that a person deciding whether to use it and an agent reading it with no
previous context both understand it quickly. A diagram is welcome where it helps more
than text. It comes after [023](023-pending-work-while-away.md) and
[024](024-friction-in-hand-over.md), so it describes the workflow as they leave it.

Today the README's "How it works" is four steps and the autonomy levels. It says little
about what a project gets (one shared file plus its own `AGENTS.md`), what a project needs
for each level, how work flows through a task's statuses, how several agents and reviews
fit, and what stays the user's at every level.

## Done when

- A reader learns from the README, in this order: what the workflow is and is not; how a
  request becomes a finished change (sizing, steps, task file, hand-over); who decides what
  at each autonomy level, and what always needs the user; what a project needs; what setup
  and updates do. Each in a few lines, linking to `workflow/WORKFLOW.md` for detail instead
  of repeating it. *Met:* the intro and "What a project gets" say what it is and is not
  (instructions, not an application or a lock; two files; no provider or tool required),
  then "How a request becomes a change", "Who decides what", "What a project needs", and
  "Start using it" and "Update it", each opening with a line on what the message does.
  The request section links to `WORKFLOW.md` for detail.
- At most two diagrams, each one showing something the text alone shows worse (for example,
  the path of a request, or the task statuses), written so that GitHub renders them and an
  agent reading the source still understands them. *Met:* one Mermaid flowchart, the path
  of a request from sizing to who integrates it. A second one, on what setup and update do
  to the two files, was dropped after review: the text already said all of it. Each node
  is a plain sentence. It renders with the Mermaid CLI 11.4.2.
- Nothing in the README contradicts `WORKFLOW.md`, the philosophy or the goals; it names
  no provider or tool as required. *Met, by reading them side by side:* see Decisions for
  where the README simplifies. "Current state" still names what was tried, as options.
- The setup and update messages keep their meaning. If they change at all, the pull request
  says so and waits for the user, as `AGENTS.md` asks. *Met:* they are unchanged, byte for
  byte; the check compares them with `main` and finds no difference.
- An agent with no previous context, given only the README, answers correctly: what happens
  when I ask for a change; what will it never do without asking me; how do I start; how do I
  move to the autonomous level. Its answers are kept in Evidence. *Met:* two runs, both
  correct; one overstatement found by the first was fixed before the second.
- `python3 scripts/check.py` passes. *Met,* after the change to the check below.
- An agent that did not build it reviews it before the pull request. *Met:* a Claude
  Sonnet 5.5 agent; its fixes are applied (see Decisions). The fresh-agent runs read the README before
  those fixes, which only bring it closer to `WORKFLOW.md`.

## Plan

1. Read the README, `WORKFLOW.md`, the philosophy, the goals and the changelog as merged
   after 023 and 024.
2. Rewrite "How it works" and whatever else needs it; keep the README short (about its
   current length, longer only where a diagram replaces text).
3. Test it with a fresh agent and the four questions; fix what it gets wrong.
4. Review; pull request.

## Decisions

- Asked by the user on 2026-12-21, with freedom over structure and diagrams. (User)
- Starts when 023 and 024 are finished. (Agent)
- **Structure.** The old "How it works" is split into "What a project gets", "How a request
  becomes a change", "Who decides what" and "What a project needs"; setup, update, current
  state and links stay. "What a project gets" comes before the request because the rest
  names `AGENTS.md`; it is part of what the workflow is. (Agent)
- **Diagrams.** The path of a request, because the sizing branches and the levels meeting at
  integration read worse as prose; and the two files with what setup and update do to each,
  because "the shared file is replaced, the project's file changes only with your yes" is
  the update model in one picture. Task statuses got no diagram: `WORKFLOW.md` names the
  statuses but not every transition, so a state diagram would have to invent some. A
  three-column layout of the files diagram, without its one crossing line, needed invisible
  links and read worse; the simple one stays. (Agent)
- **Autonomy as a table,** the same rows as `WORKFLOW.md`, with "You" for "User" and
  "Merging the change" for "Integrating the change", the word the old README used. (Agent)
- **Simplifications, not contradictions.** A small change is described by its three
  conditions; the mistakes paragraph, the coordinator, the arrangement's fallbacks and the
  rules for raising a level with evidence for each decision are left to `WORKFLOW.md`.
  "Adding an exception to a check" needs the user "unless `AGENTS.md` allows it", as
  `WORKFLOW.md` says; the first draft said "always", and the first fresh agent repeated it.
  (Agent)
- **Length.** 160 lines against 104. About 25 are the two diagrams and 8 the autonomy
  table; the rest is what "Done when" asks the README to cover that it did not: what a
  project gets, what stays the user's beyond the table, moving up, and what a project
  needs. Each is one short paragraph. (Agent)
- **The setup and update messages are unchanged.** Moving the "local files" sentence up to
  "What a project gets" removed its repeat after the setup message; the messages themselves
  did not change. (Agent)
- **`scripts/check.py` leaves Mermaid blocks out of what projects receive.** It treated
  every fenced block in the README as a setup or update message, so the diagrams made it
  ask for version 2 and a changelog entry, though nothing a project receives changed. A
  block whose info string is `mermaid` is now skipped; any other block, such as the two
  `text` blocks that hold the messages, still counts. Raising the version instead would tell every
  project to update for nothing. (Agent)

- **Review** (Claude Sonnet 5.5, did not build it): integrate after fixes. Applied by the
  coordinating agent: "moving up" now says "in a row" and "evidence for each decision the
  next level hands over"; destructive actions and new scope are no longer joined as "those
  last two"; a small change is one where the *request* says what to change; "requires no
  provider, model or tool beyond Git"; the link to `WORKFLOW.md` moved to the request
  section; the diagram's edge and hand-over labels shortened; "`done` means handed over,
  not merged"; the files diagram and two sentences that repeated `WORKFLOW.md` (outside
  content, parallel work) dropped. 154 lines. The reviewer confirmed the setup and update
  messages are byte-identical to `main`, and that the `check.py` change still catches a
  message edit, a relabelled block, an unclosed fence and `~~~` fences. (Agent, 2026-12-21)
- The user let the coordinating agent integrate this task. (User, 2026-12-21)

## Evidence

- **Fresh agent, run 1.** Only `README.md` in an empty folder under `/tmp`, outside any
  repository and with no `AGENTS.md` or `CLAUDE.md` above it; `claude -p` with the user's
  settings left out (`--setting-sources project`), only read tools, no web, a 1 USD limit,
  model Sonnet. Asked the four questions, using only the README. Answers, summarised:
  1. *Change:* sizes it; a question gets an answer with evidence; a small change (says what
     to change, easy to undo, not security-sensitive) is done on a branch, checked and
     reported; anything else gets a task file and shape, build, check, hand over. You
     approve the plan at guided; you merge at guided and reviewed; the agent merges at
     autonomous once checks that run without it pass.
  2. *Never without asking:* new scope or product decisions; destructive, irreversible or
     security-sensitive actions; adding an exception to a check; changing the project to
     add what it lacks. Your yes can be in the request. Ideas outside it become `proposed`
     tasks only you turn into work.
  3. *Start:* paste the setup message in a Git project; it inspects, runs checks,
     recommends a level, asks once, writes `workflow/WORKFLOW.md` and `AGENTS.md`, shows the
     result without committing; commit if you like it.
  4. *Autonomous:* the agent suggests the next level after several tasks approved without
     corrections; only you raise it, by editing the line in `AGENTS.md`; it also needs
     checks that run without an agent, else it works as at reviewed; it suggests going down
     if something gets through.
  It said, correctly, that the README does not say how many tasks are "several" or the
  exact wording of the level line. All correct, except that the check exception is not
  "always" the user's if the project's file allows it, which came from the README's wording:
  fixed. 0.05 USD.
- **Fresh agent, run 2,** after the fix, the same set-up with Opus. The same four answers,
  now with "unless `AGENTS.md` allows it", plus the warning that these are instructions,
  not a technical lock. It listed as unsaid how to set up the automatic checks, which the
  README leaves to `WORKFLOW.md` and setup. 0.23 USD.
- **The check change.** `main`'s `scripts/check.py` on this change: `FAIL version`, asking
  for version 2. With the change: all checks pass. Against the function: the README's
  fenced blocks equal `main`'s; an edit inside a diagram, or a new `~~~ mermaid` block, is
  ignored; an edit to the setup message, or a new `text` block, is caught.
- **Diagrams** rendered to PNG with `@mermaid-js/mermaid-cli` 11.4.2 and looked at: both
  render, with no parse error; the request path reads top to bottom with no crossing.
- **Not checked:** the rendering on GitHub itself, and how a person who does not know the
  workflow reads it.
