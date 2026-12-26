# Goals

What we want to achieve and where we stand. The foundations behind it are in
[philosophy.md](philosophy.md).

This document is expected to change often. The philosophy changes rarely: before
changing a principle, write down what we learned that makes it wrong.

## Goal

A workflow for building software with AI agents that is meant to carry a project from
idea to production and to keep it healthy afterwards. The user decides what matters.
Agents do the rest and show evidence that it works.

It is meant to cover the whole cycle:

1. **Shape:** clarify the idea, research, specify and split the work.
2. **Build:** implement, test and review until a change is ready to integrate.
3. **Ship:** integrate, release and check the result.
4. **Maintain:** react to errors, alerts and recurring work.

Today it covers shaping and building changes, alone or several at once, and shipping them:
who integrates and who releases. How to release has no text of its own, because in
[our trial](../tasks/029-ship.md) agents already did it well without it. Maintaining is not covered yet.

## Not goals

- Building another model, editor or agent application.
- Supporting every tool from the first day.

## How we know it works

- A new or existing project is ready to use after one short setup conversation.
- The user can step away and, on return, see quickly what was done, what proves it
  and what needs a decision.
- Changing the model, tool or autonomy level does not mean starting again.
- Updating the workflow does not break the projects that use it.
- Removing any part would be noticed. If not, it should go.

## Current bets

These are decisions for now, not commitments. Change them by editing the row.

| Topic | Today | Revisit when |
|---|---|---|
| Audience | Built for our own use first, usable and extensible by others | Other people start using it |
| Shape | A shared core (`workflow/`) plus a thin layer in each project (`AGENTS.md`). If the project cannot commit them, both stay in a [folder outside it](local-files.md). Every task reads the project's file, so it holds only what every task needs and links the project's documents, by topic, each with when to read it; an agent that adds to it removes what the code or the history shows no longer holds, merges what repeats and asks before removing anything else the user wrote. Setup moves the rest of an existing file to those documents, without dropping a rule of the user's unasked; with local files they go in the same folder, and setup and the update offer the same for the instructions the project has committed, which every task loads too, changing them only with a yes ([028](../tasks/028-long-committed-instructions.md)). Agents already read a linked document when the task touches its topic and leave it alone otherwise, already say in the task file what must not change, and already say when the diff reaches outside the intent: no sentence for those ([027](../tasks/027-project-file-as-index.md)) | Real use of either shape gets in the way, or a project's file grows long again |
| Setup and updates | Messages in the [README](../README.md) that the user pastes to their agent. `WORKFLOW.md` has a version, a whole number that grows by one; the [changelog](../CHANGELOG.md) says what each version changed and what the project's own file needs, and updating reports it and changes that file only with the user's yes. `scripts/check.py` makes every change to what projects receive raise the version ([011](../tasks/011-versions.md)) | It falls short in a real project |
| Core contents | Text: `WORKFLOW.md` only. The [philosophy](philosophy.md) allows small scripts for what is deterministic; the core has none, and setup and updates copy one file; the scripts in this repository (`scripts/`, [`bench/`](../bench/README.md), [`maintain/`](../maintain/README.md)) are for building it, not for projects. `WORKFLOW.md` asks agents to turn a repeated mistake into a design, a check or a test, and leaves a check's exceptions to the user ([013](../tasks/013-lessons-in-structure.md)). Approvals for destructive steps stay text: technical locks wait until something gets through ([006](../tasks/006-uncommitted-projects.md), [020](../tasks/020-needs-and-tools.md)) | A deterministic step goes wrong in real use, or a guarantee the core needs cannot be text |
| Needs | The [philosophy](philosophy.md) asks the core to name what each autonomy level needs and setup to recommend what is missing. `WORKFLOW.md` names them in "What a project needs": one command that runs every check; a way to see the application working; and, for the autonomous level, checks that run without an agent, since it integrates once they pass ([015](../tasks/015-integrate-what-was-reviewed.md)); until a project has them, the agent works as at the reviewed level and says so ([022](../tasks/022-open-questions.md)). Setup runs what the project has, writes it in the project's file as it ran, and proposes what is missing as a first task, added only with the user's yes ([014](../tasks/014-setup-builds-the-environment.md)). Other candidate seen: something that starts agents when the user is not there (see the open questions, and [018](../tasks/018-maintain-design.md)) ([020](../tasks/020-needs-and-tools.md)) | A named need proves unnecessary in real use, or work that starts without the user names its own |
| Default autonomy | None. Setup recommends a level and the user confirms it | Real use shows a level that suits most projects |
| Autonomy levels | Guided, reviewed and autonomous, defined in [WORKFLOW.md](../workflow/WORKFLOW.md) | A project needs something between two levels |
| Stages | Shape and Build, in [WORKFLOW.md](../workflow/WORKFLOW.md). Ship as who integrates and releases, with no steps for how: in a real release and in trials agents already checked before, looked in production at what had changed and said what was live, and in the trials where it broke they went back ([029](../tasks/029-ship.md)). Maintain only in this repository: a first version in [maintain/](../maintain/README.md) answers a failed check on `main` with one draft or a note. The user turned its starter on, on one machine, after one real failure ended in a correct draft ([018](../tasks/018-maintain-design.md), [021](../tasks/021-maintain-first-version.md)) | A real release goes wrong in a way the text could have prevented, or another project needs to maintain with the workflow |
| Order of principles | One order, in the [philosophy](philosophy.md), used to design the workflow. A project has no setting for it: it copies only `WORKFLOW.md`, which does not carry the order | A real project needs a different order |
| Token cost | A principle in the [philosophy](philosophy.md), with no rules of its own in `WORKFLOW.md`: in [our trial](../tasks/004-cost-and-quality.md) they changed nothing | Agents waste tokens or skip checks in real use, or we use a less capable model |
| Tasks | One file per task, in the repository or in the project's local folder. Agents write ideas outside a task's intent as `proposed` tasks, which only the user turns into work ([017](../tasks/017-unattended-work.md)); agents wait for that without a sentence ([032](../tasks/032-real-use-feedback.md)). With task files committed, agents already put one in the change where the idea came up and renumber a clash when integrating; asked what is pending, they list the tasks on the main branch and on every unintegrated branch, by status. No script and no sentence for any of it ([022](../tasks/022-open-questions.md)) | The files get in the way, issues fit better, `proposed` tasks pile up, or agents miss tasks when listing them |
| Coordinator | An option for several independent tasks at once, in [WORKFLOW.md](../workflow/WORKFLOW.md). In [our trial](../tasks/005-coordinator.md) it cost almost twice as much; what helped most was the brief it gave each agent | Real use shows it saves the user's attention, or that it never gets used |
| Agent arrangement | Optional lines in the project's file: who builds, who reviews and when, whether a coordinator is used, with which models, on which provider or account and which one takes over. Accounts are personal, so a file that others share, or whose repository is public or will be, leaves them out ([032](../tasks/032-real-use-feedback.md)). Setup recommends them; with nothing written the agent chooses. Balanced by role, not by measuring use ([008](../tasks/008-accounts.md)) | Real use shows they are always the same, nobody writes them, or a split by role still runs an account out |
| First environments | Claude Code in the terminal, and T3 Code. Both work with Claude, with one or several accounts. They are options that were tried, listed here and in the README, never required. The text covers other providers, but none has been tried | We need another tool or provider |
| Models | The text was tried with Claude Opus 5.6: of the thirteen pieces of text that earlier trials kept, ten still change what agents do, and what needed no text still works, with three changes to watch ([030](../tasks/030-models-5-6.md)). The other three made no clear difference; version 4 drops the one on who turns a `proposed` task into work, and the other two stay ([032](../tasks/032-real-use-feedback.md)). Most of the 18 points that a second real project raised got no text, because in short trials agents already did it: watch whether they come back in long threads | The arrangement changes model: run the [bench](../bench/README.md) again |
| First projects | This repository, then two personal projects ([026](../tasks/026-try-on-a-personal-project.md), [032](../tasks/032-real-use-feedback.md)) | The first version works in all of them |
| Language | English in the repository; agents reply in the user's language | Contributors need something else |

## Open questions

- How do updates reach projects that already use the workflow, without the user asking?
  Today the user asks, and the changelog says what each version needs
  ([011](../tasks/011-versions.md)).
- How does work start without the user asking? For failed checks, in this repository only:
  a timer on the user's machine starts the Maintain loop
  ([021](../tasks/021-maintain-first-version.md)). Nothing yet for other projects or for
  reports from people. In the one other project looked at, what was needed was not a failed
  check but a notice of what goes bad with time, such as dependencies
  ([031](../tasks/031-real-maintenance.md)).
