# Changelog

The versions of the workflow, newest first. A project keeps a copy of
[WORKFLOW.md](workflow/WORKFLOW.md), whose `Version:` line names its version, and its own
file: `AGENTS.md`, or `project.md` in a local folder if it keeps the workflow out of Git.
Updating replaces the copy whole and never the project's own file, so each entry says what
changed and, after "In your project:", what to change in that file, or "nothing".

Entries also cover the [setup message](README.md#start-using-it) and
[local files](docs/local-files.md): a project already set up does not receive them again,
so what they would now write in a project's file is listed here too.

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
