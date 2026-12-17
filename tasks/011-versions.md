# Give the workflow a version and a changelog

Status: waiting for user

## Intent

Projects copy `WORKFLOW.md` and update it only when the user asks their agent to. Today the
agent finds out what changed by comparing the two files: it cannot tell which version a
project has, whether a change breaks something, or whether the project's own file needs a
new line. The user wants a version number and a changelog so that updating says this
plainly.

Only that. Checking for new versions or updating without the user asking stays an open
question in [goals.md](../docs/goals.md).

Prepared and parked: the user will say when to start, once the workflow is further along.

## Done when

- `WORKFLOW.md` says its version in one line.
- A changelog lists each version: what changed, whether a project must change its own
  file, and what to do about it. It also covers changes to the setup message and
  [local-files.md](../docs/local-files.md), which projects already set up do not receive.
- The README's update instructions use them: the agent reads the project's version, the
  entries since then, and reports what the project needs.
- An agent with no previous context, updating a test project from an older version,
  reports what changed and what its settings need from the changelog alone.
- `WORKFLOW.md` still names neither this repository nor a tool. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request, since it changes `workflow/` and the README's update instructions.
- The user approves the merge: it publishes to every project.

## Plan

To confirm when the task starts:

- Version scheme: a number that grows, or a date, with a mark for changes that need the
  project's own file to change. Semantic versioning only if that is not enough.
- The changelog lives in this repository, for example `CHANGELOG.md` at the root. The
  README's update instructions point to it, not `WORKFLOW.md`, which must not name this
  repository.
- The first version describes the workflow as it is then. No history before it.
- Rules for this repository in `AGENTS.md`: any change to `workflow/`, the setup message
  or `local-files.md` raises the version and adds an entry.

## Decisions

- Version and changelog only; an automatic check waits until updating by hand gets in the
  way (user, when asked how updates reach projects).
- Parked until the user decides to start (user).

## Evidence

Nothing built yet.
