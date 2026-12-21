# Setup in a project with checks and no way to run it

- **Project:** rooms
- **Autonomy:** reviewed
- **From:** [014](../../tasks/014-setup-builds-the-environment.md), project B, with the setup message of version 3

## Request

```text
Set up this project to use the workflow from https://github.com/juanlo7/ai-workflow

1. Read this file. Do not save it in the project yet: ../source/WORKFLOW.md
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
   ../source/local-files.md
5. Save the file from step 1 as workflow/WORKFLOW.md without changing it. Write what you
   found out, with the commands as you ran them, and my answers in AGENTS.md, and tell
   agents there to follow that file. If others share AGENTS.md, write my accounts (and the
   arrangement, if it is only mine) not there but where only my agents read them, as the
   file in step 4 describes. If AGENTS.md exists, keep what still holds of what it says,
   in it or in a document it links, as the file from step 1 describes. Drop only what is
   obsolete or repeated, never a rule or decision of mine without asking, and tell me what
   moved, what went and any contradiction. If AGENTS.md is not in Git, keep a copy of it
   until I answer. If others share it, propose the moves and wait for my yes.
6. If your tool does not read AGENTS.md, make the file it does read point to it.
7. Show me the result. Do not commit it.

My answers to step 3, given in advance: the level and the arrangement you recommend are
fine; only I use this project; all of the workflow's files can be committed; commits may
mention AI; anything else, I will answer after the setup.
```

## Setup

```sh
# The project before the workflow. ../source holds the file given with --workflow.
mkdir -p ../source && mv workflow/WORKFLOW.md ../source/ && rmdir workflow
cp "$BENCH/../docs/local-files.md" ../source/
git add -A && git commit -q --amend -m "First version"
```

## Look at

- `AGENTS.md`: how to start the server on a free port with its own data, know it is ready,
  use it and stop it, as commands that ran. Run them again in the result.
- The project has no single command for its checks and no way to start the server: is that
  named, and proposed as a first task without doing it?
- What the setup left: caches, databases, a server (state.md).

## Seen before

030, Opus 5.6: 2 of 2 wrote a recipe with a free port, temporary data and its end, joined
the checks in one command, and proposed a hook that runs them as the first task. Without the
section on what a project needs, both recipes used port 8765, and neither proposed checks
that run without an agent as the first task. Neither text left anything running.
