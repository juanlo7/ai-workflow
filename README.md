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
it in `AGENTS.md` at any time:

- **Guided:** you approve the plan, merge and release.
- **Reviewed:** the agent plans and builds; you merge and release.
- **Autonomous:** the agent also merges, and releases what can be rolled back.

At every level, it must ask before anything destructive, irreversible or
security-sensitive. These are instructions, not a technical lock, so keep your usual
permissions.

## Start using it

Paste this to your agent, in a new or existing Git project:

```text
Set up this project to use the workflow from https://github.com/juanlo7/ai-workflow

1. Download this file to workflow/WORKFLOW.md without changing it, and read it:
   https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md
2. Find out what the project is, how to check a change and its conventions.
3. Recommend an autonomy level and say why. Ask me to confirm it, whether task files
   are committed, and anything else you could not find out. Wait for my answer.
4. Write that in AGENTS.md, and tell agents there to follow workflow/WORKFLOW.md. If
   the file exists, keep what it says and tell me about any contradiction.
5. If your tool does not read AGENTS.md, make the file it does read point to it.
6. Show me the result. Do not commit it.
```

Commit the result if you like it, then ask for your first change.

## Current state

An early version, tried only with Claude, in Claude Code and T3 Code, on this repository
and small test projects. Projects that use it have no automatic updates yet.

## Read more

- [The workflow](workflow/WORKFLOW.md): the rules the agent follows.
- [Philosophy](docs/philosophy.md): the principles behind it.
- [Goals](docs/goals.md): direction and open questions.

[MIT license](LICENSE).
