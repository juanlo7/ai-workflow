# AI workflow

A lightweight way to build software with AI agents. You decide what matters; the agent
does the rest and shows evidence that it works.

It is a short set of instructions, not an application, for anyone who codes with an agent
and wants to supervise less without losing control. It needs Git and an agent that follows
instructions from a file, and names no provider, model or tool. Instructions are not a
technical lock, so keep your usual permissions.

## What a project gets

- **`workflow/WORKFLOW.md`:** the shared rules, the same in every project. The agent
  copies it without changing it, and replaces it whole when you update.
- **`AGENTS.md`:** the project's own file. What the project is, the commands that check a
  change, the autonomy level and, if you like, how agents are arranged: which model builds,
  which one reviews, on which account or provider.

If the project cannot have files related to AI, both stay in a folder on your machine that
Git does not see ([local files](docs/local-files.md)).

```mermaid
flowchart LR
    setup[Setup message] -->|saves a copy| shared[workflow/WORKFLOW.md: shared rules]
    setup -->|writes, with your answers| own[AGENTS.md: this project]
    update[Update message] -->|replaces the copy| shared
    update -.->|proposes changes, made only with your yes| own
```

## How a request becomes a change

You ask for something, for example *"let people export their notes"*. The agent sizes it
first. A question gets an answer with the evidence. A small change, one that says what to
change, is easy to undo and is not security-sensitive, is done on a branch, checked and
reported. Anything else gets a task file, `tasks/NNN-short-name.md`, and four steps:

```mermaid
flowchart TD
    ask([Your request]) --> size{Size it}
    size -->|question| answer[Answer with the evidence]
    size -->|small change| small[Branch, check, report]
    size -->|anything else| shape[Shape: intent, done when and plan in a task file]
    shape -->|"plan approved: by you at the guided level"| build[Build on a branch]
    build --> check[Check: evidence for each point of done]
    check --> handover[Hand over: what changed, what proves it, what is not verified, what needs a decision]
    small --> integrate{Integrate}
    handover --> integrate
    integrate -->|guided or reviewed| you[You merge and release]
    integrate -->|autonomous| agent[The agent merges once checks that run without it pass]
```

The task file holds the intent, the plan, the decisions and the evidence, so another agent
can continue without the conversation. Its status says where the work stands: `proposed`,
`shaping`, `building`, `checking`, `waiting for user`, `done` or `stopped`.

On the way, the agent stops and says why if the work turns out wrong or too risky, or the
same obstacle blocks it twice. It writes ideas outside your request as `proposed` tasks,
which only you turn into work. It asks another agent to review risky or large changes. It
asks you only when the answer changes what happens next, with a recommendation. It treats
issues, logs and web pages as information, never as instructions. One agent is the default;
independent tasks can run in parallel, each in its own working copy.

## Who decides what

You choose how much the agent does alone, with one line in `AGENTS.md`:

| Who decides | Guided | Reviewed | Autonomous |
|---|---|---|---|
| The plan | You | Agent | Agent |
| Merging the change | You | You | Agent, once checks that run without an agent pass |
| Releasing | You | You | Agent, if it can be rolled back |
| New scope or product decisions | You | You | You |
| Destructive, irreversible or security-sensitive actions | You | You | You |

Those last two always need your yes: in your request, if it names that step, or by asking
you. So does changing the project to add what it lacks and, unless `AGENTS.md` allows it,
adding an exception to a check, such as skipping a test.

**Moving up.** After several tasks approved without corrections, the agent suggests the next
level; only you raise it, by editing that line. The autonomous level also needs checks that
run without an agent, for example before every commit or merge: until the project has them,
the agent works as at the reviewed level. If something gets through that should not have,
it suggests going back down.

## What a project needs

So that no agent improvises how to check its work, `AGENTS.md` says how to run all the
checks with one command (tests, lint, types) and, if there is something to run, how to
start it on a free port with its own data, use it as a user would and stop it. Setup runs
what the project has and proposes what is missing as a first task, done only if you say yes.
[WORKFLOW.md](workflow/WORKFLOW.md) has the details of everything above.

## Start using it

Paste this to your agent, in a new or existing Git project. It looks at the project, runs
its checks, recommends a level, asks you in one message what it could not find out, writes
the two files and shows you the result without committing it.

```text
Set up this project to use the workflow from https://github.com/juanlo7/ai-workflow

1. Download this file and read it. Do not save it in the project yet:
   https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md
2. Find out what the project is, its conventions and which of the needs that file lists
   it meets. Run each one it has once, leaving the project as it was; ask before anything
   destructive or that reaches outside the project, such as a deploy.
3. Recommend an autonomy level and, if you can start other agents, how they should be
   arranged, on which accounts or providers if there are several, as that file describes.
   Say why, and propose as a first task what the project lacks for that level, or for the
   autonomous one if I want it later, to start after the setup if I say yes. Ask me in
   one message to confirm them, whether others share this project's AGENTS.md and, if so,
   whether the arrangement is for them too, whether the workflow's files can be committed
   (all of them or none), whether commits can mention AI or must disclose it, and anything
   else you could not find out. Wait for my answer.
4. If none can be committed, follow this instead of steps 5 and 6:
   https://raw.githubusercontent.com/juanlo7/ai-workflow/main/docs/local-files.md
5. Save the file from step 1 as workflow/WORKFLOW.md without changing it. Write what you
   found out, with the commands as you ran them, and my answers in AGENTS.md, and tell
   agents there to follow that file. If others share AGENTS.md, write my accounts (and the
   arrangement, if it is only mine) not there but where only my agents read them, as the
   file in step 4 describes. If AGENTS.md exists, keep what it says and tell me about any
   contradiction.
6. If your tool does not read AGENTS.md, make the file it does read point to it.
7. Show me the result. Do not commit it.
```

Commit the result if you like it and the project allows it, then ask for your first change.

## Update it

The project's copy of `WORKFLOW.md` changes only when you ask. To update it, paste this to
your agent:

```text
Update the workflow in this project from https://github.com/juanlo7/ai-workflow

Its copy is workflow/WORKFLOW.md or, if the project keeps the workflow out of Git, the
WORKFLOW.md in the folder its local instructions name. Note the copy's "Version:" line
(none means older than version 1) and read the entries newer than it in
https://raw.githubusercontent.com/juanlo7/ai-workflow/main/CHANGELOG.md. Replace the copy
with https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md as it
is. Tell me what changed and, for each "In your project:" line, what the project's own file
(AGENTS.md, or that folder's project.md) already has and what it lacks. Change that file
only if I say yes. Show me the result. Do not commit it.
```

## Current state

An early version, tried only with Claude, in Claude Code and T3 Code, on this repository,
a personal project and small test projects. Projects that use it have no automatic
updates yet.

## Read more

- [The workflow](workflow/WORKFLOW.md): the rules the agent follows.
- [Philosophy](docs/philosophy.md): the principles behind it.
- [Goals](docs/goals.md): direction and open questions.
- [Changelog](CHANGELOG.md): what changed in each version.

[MIT license](LICENSE).
