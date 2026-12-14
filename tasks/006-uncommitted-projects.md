# Use the workflow without committing its files

Status: shaping

## Intent

The user wants to use the workflow in their own projects, including those where files
related to AI cannot be committed. The philosophy already promises it: "The workflow can
run without adding any file to the project's history." Nothing explains how.

## Done when

- A project can use the workflow with its files only on the user's machine: rules,
  project file and task files.
- Neither its history nor what is pushed shows them, and an agent does not add them by
  mistake.
- It works in separate worktrees too, where files that are not committed do not appear by
  themselves.
- Setting it up takes one short conversation, like the message in the
  [README](../README.md).
- It has been tried in a real project of the user. This repository is public, so the
  evidence does not name that project or give details about it.
- The open question in [goals.md](../docs/goals.md) is answered.

## Plan

To be written by the agent that takes this task. The user approves it together with
"Done when", which an agent proposed.

Note the tokens, the time and how often the user was asked. [005](005-coordinator.md)
needs them to compare.

## Context

The message in the README sets up a project that can commit the files. It was tried in an
empty project and in one with code, both temporary. It asks whether task files are
committed, but not about the rest, and it ends by inviting the user to commit the result.

The project may already have its own committed `AGENTS.md`. The plan has to cover it.

Where disclosing the use of AI is required, the workflow does not hide it.

How projects receive a new version of the workflow is a different question and not part of
this task, even if the trial makes this the second project that uses it.

Needed from the user before planning:

- Which project to try it in.
- Which files can be committed there, whether commits can mention AI and whether
  disclosing it is required.

## Decisions

None yet.

## Evidence

Nothing yet.
