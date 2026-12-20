# AI workflow

A lightweight way to build software with AI agents. You decide what matters; the agent
does the rest and shows evidence that it works.

It is a short set of instructions, not an application, for anyone who codes with an agent
and wants to supervise less without losing control.

## How it works

You ask for something, for example *"let people export their notes"*. The agent:

1. Writes a task file: what you want, how to know it is done and a short plan.
2. Builds it on a branch.
3. Checks it and keeps the evidence.
4. Reports what changed, what proves it and what you need to decide.

Small changes skip the task file. You choose how much the agent does alone, and change
it in `AGENTS.md` at any time, or in the local file that replaces it if the project keeps
the workflow out of Git:

- **Guided:** you approve the plan, merge and release.
- **Reviewed:** the agent plans and builds; you merge and release.
- **Autonomous:** the agent also merges once checks that run without an agent pass, and
  releases what can be rolled back.

You can also write there how agents are arranged, such as which model builds and which
one reviews, and on which account or provider if you have several, so that a request does
not have to say it. If others share the project, your accounts go in a file only your
agents read.

At every level, it needs your yes before anything destructive, irreversible or
security-sensitive: in your request, if it names that step, or by asking you. These are
instructions, not a technical lock, so keep your usual permissions.

## Start using it

Paste this to your agent, in a new or existing Git project:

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

If the project cannot have files related to AI, they stay in a folder on your machine and
Git does not see them. [Local files](docs/local-files.md) explains how.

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
only if I say yes.
```

The [changelog](CHANGELOG.md) lists every version and what each asks of the project's own
file, which updates never replace.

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
