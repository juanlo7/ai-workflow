# Changelog

The versions of the workflow, newest first. A project keeps a copy of
[WORKFLOW.md](workflow/WORKFLOW.md), whose `Version:` line names its version, and its own
file: `AGENTS.md`, or `project.md` in a local folder if it keeps the workflow out of Git.
Updating replaces the copy whole and never the project's own file, so each entry says what
changed and, after "In your project:", what to change in that file, or "nothing".

Entries also cover the [setup message](README.md#start-using-it) and
[local files](docs/local-files.md): a project already set up does not receive them again,
so what they would now write in a project's file is listed here too.

## Version 4

From a second real project. Accounts stay out of the project's file also when its
repository is public or will be: anyone can read it there, and what is pushed stays in the
history. Before, only sharing the file with others kept them out. Setup now looks at
whether the repository is public, asks whether a private one will be, and gives each
question its options, so that a short answer has only one meaning. With
[local files](docs/local-files.md) next to a committed `AGENTS.md`, setup checks that the tool
loads both, since some stop loading `AGENTS.md` when they find a local file, and that the
project's checks still pass with the local files in place. `WORKFLOW.md` also drops the
sentence that only the user turns a `proposed` task into work, because agents did the same
without it.

In your project: if it keeps the workflow out of Git, nothing. Otherwise, find out whether
its repository is public and, if it is not, ask whether it will be. If it is or will be and
`AGENTS.md` names the user's accounts, propose moving them to a local file as "Only what is
personal" in [local files](docs/local-files.md) describes, and say that what was already
pushed stays in the history. If the project also has a local file, check that the tool
loads both, as step 5 of that section says, and propose what it says if it does not.

## Version 3

For projects that keep the workflow out of Git ([local files](docs/local-files.md)). Every
task there loads the instructions the project has committed as well as `project.md`, but
version 2's advice on what every task needs reached only `project.md`. Setup with local
files now tells the user when the committed instructions hold what only some tasks need,
and offers to move it without changing them. `WORKFLOW.md` changes only in its version line.

In your project: if it keeps the workflow in a local folder and the instructions it has
committed hold what only some tasks need, such as testing rules, release steps or old
notes, tell the user that every task loads them and offer to move that to documents by
topic that they link, each with when to read it, as version 2 proposes for the project's
file. They are committed and others may share them, so only offer it: change nothing
without the user's yes. Otherwise, nothing.

## Version 2

Every task reads the project's file, so it now holds only what every task needs, in short
sections: what the project is, how to check and see it work, the autonomy level and how
agents are arranged. What only some tasks need goes in the project's documents, by topic,
and the file links each one with when to read it. When an agent adds to the file, it
removes what the code or the history shows no longer holds and merges what repeats, says
so, and asks before removing anything else the user wrote. Setup, on a project whose
`AGENTS.md` already exists, now keeps what still holds of it there or in a document it
links, instead of keeping all of it in `AGENTS.md`: it drops only what is obsolete or
repeated, never a rule or decision of the user without asking, says what moved and what
went, and, if others share the file, proposes the moves and waits for a yes. With
[local files](docs/local-files.md), the documents the project's file links go in the same
local folder, unless the user says they can be committed.

In your project: if the project's own file holds what only some tasks need, such as testing
rules, release steps or notes on one part of the code, propose moving it to documents by
topic that the file links, each with when to read it ("`docs/testing.md`: when adding or
changing tests"), and removing what is obsolete or repeated; nothing that still holds is
lost, and a rule or decision of the user stays unless they agree. If the project keeps the
workflow in a local folder, those documents go there too, unless the user says they can be
committed. All of this changes the project's file, so it needs the user's yes.

## Version 1

The first numbered version: the workflow as it stood when versions began, in December 2026.
A copy with no `Version:` line is older than this one, and may come from before the
workflow asked each project to say how its work is checked.

In your project: if the copy you replaced had no `Version:` line, check that the project's
own file has each of these, and propose adding what is missing; it changes the project, so
it needs the user's yes. "What a project needs" in `WORKFLOW.md` says more.

- **Checks:** one command that runs all of them, such as tests, lint and types, and shows
  whether they passed, written as it ran.
- **Seeing it work,** if there is something to run: how to start it on a free port picked
  each time and on its own copy of the data, know it is ready, use it as a user would, keep
  the evidence and stop it.
- **At the autonomous level,** checks that run without an agent, for example before every
  commit or merge. Until the project has them, agents work as at the reviewed level.
- **Task files:** whether they are committed or stay local, and where they go if not in
  `tasks/`.
- **Commits:** whether commits and pull requests may mention AI, or must disclose it.
- **Optional:** how its agents are arranged: who builds, who reviews, with which models and
  on which account or provider. If others share the file, accounts go where only the
  user's agents read them.
