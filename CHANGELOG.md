# Changelog

The versions of the workflow, newest first. A project keeps a copy of
[WORKFLOW.md](workflow/WORKFLOW.md), whose `Version:` line names its version, and its own
file: `AGENTS.md`, or `project.md` in a local folder if it keeps the workflow out of Git.
Updating replaces the copy whole and never the project's own file, so each entry says what
changed and, after "In your project:", what to change in that file, or "nothing".

Entries also cover the [setup message](README.md#start-using-it) and
[local files](docs/local-files.md): a project already set up does not receive them again,
so what they would now write in a project's file is listed here too.

## Version 2

Every task reads the project's file, so it now holds only what every task needs, in short
sections: what the project is, how to check and see it work, the autonomy level and how
agents are arranged. What only some tasks need goes in the project's documents, by topic,
and the file links each one with when to read it. When an agent adds to the file, it
removes what is obsolete and merges what repeats. Setup, on a project whose `AGENTS.md`
already exists, now keeps what still holds of it there or in a document it links, and says
what moved and what went, instead of keeping all of it in `AGENTS.md`.

In your project: if the project's own file holds what only some tasks need, such as testing
rules, release steps or notes on one part of the code, propose moving it to documents by
topic that the file links, each with when to read it ("`docs/testing.md`: when adding or
changing tests"), and removing what is obsolete and merging what repeats. Nothing that still
holds is lost. It changes the project's file, so it needs the user's yes.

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
