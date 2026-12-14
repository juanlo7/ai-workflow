# Use the workflow without committing its files

Status: done

## Intent

The user wants to use the workflow in their own projects, including those where files
related to AI cannot be committed. The philosophy already promises it: "The workflow can
run without adding any file to the project's history." Nothing explains how.

## Done when

- A project can use the workflow with its files only on the user's machine: rules,
  project file and task files.
- Neither its history nor what is pushed shows them, and an agent does not add them by
  mistake.
- The instructions the project already has committed keep working.
- It works in separate worktrees too, where files that are not committed do not appear by
  themselves.
- Setting it up takes one short conversation, like the message in the
  [README](../README.md).
- It has been tried in a real project of the user. This repository is public, so the
  evidence does not name that project or give details about it.
- The open question in [goals.md](../docs/goals.md) is answered.

## Plan

Approved by the user, together with "Done when".

1. **Files outside the repository.** One folder per project on the user's machine, outside
   any checkout, with `project.md` (what `AGENTS.md` would say), `WORKFLOW.md` and `tasks/`.
   An agent cannot commit by mistake what is not in the repository, every worktree shares
   the same files, and cleaning or deleting a checkout does not lose them.
2. **One link in each checkout.** The local instructions file that the tool reads, such as
   `CLAUDE.local.md`, links to `project.md`, which gives the folder's full path. The link
   is listed in `.git/info/exclude`, not in `.gitignore`, which is committed.
3. **Worktrees.** A local `post-checkout` hook creates the link in each new one. If the
   project manages its own hooks, the setup does not touch them: it says so, and
   `project.md` tells the agent to create the link when it creates a worktree.
4. **Committed instructions.** They are not changed. `project.md` tells the agent to read
   them too, and the setup reports any contradiction. Whether commits can mention AI, and
   whether disclosure is required, is asked and written there.
5. **Setup.** The README keeps one message. It also asks whether the workflow's files can
   be committed; if not, the agent follows a short new document, `docs/local-files.md`.
   `WORKFLOW.md` does not change: it already lets the project's file say where tasks go.
6. **Trial.** In a temporary project first: one with committed instructions, one without,
   and one that manages its hooks. Then in the real one: an agent with no previous context
   does the setup from the message and, in a worktree, a research task that leaves a task
   file and does not change the project. Committing and pushing everything is tried in a
   disposable clone with a local remote.
7. **Close** the open question in [goals.md](../docs/goals.md), update the README and open
   the pull request.

Alternatives not recommended:

- *An excluded folder inside the checkout.* New worktrees do not have it, and
  `git clean -x` deletes it with the tasks.
- *Inside `.git`.* Git can never add it, but the tool tried protects that folder and blocked
  writing the task files.
- *Hooks that reject commits with these files.* With the files outside there is almost
  nothing left to reject. Add them if something gets through.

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

The user has chosen the project for the trial. Committing the files and mentioning AI are
allowed there, and disclosure is not required. The trial still keeps everything local,
because that is what this task has to prove.

## Decisions

- The project for the trial, and what can be committed in it. (User)
- The plan, with the files outside the repository and one link per checkout. (Proposed by
  the agent, approved by the user)
- The folder is `~/ai-workflow/<project>/`, easy to find, because it has no other copy.
  (Agent)
- In the real project the trial answered as the most cautious user would: guided, nothing
  committed and its own rules unchanged. The setup stays there for the user to keep,
  change or undo. (Agent)
- Merge it after the last checks. (User)

## Evidence

Tried before planning, in temporary repositories with Git and Claude Code 2.1.346:

- `.git/info/exclude` applies to every worktree. `git add -A` skips what it lists; only
  `git add -f` adds it. A pattern that ends in `/` does not match a link.
- A `post-checkout` hook runs on `git worktree add`, and the folder its links
  point to survives `git clean -fdx` and the removal of the worktree.
- `CLAUDE.local.md` is loaded when it is a link to a file outside the repository, together
  with a committed `CLAUDE.md`. A file imported or mentioned in it that is outside the
  checkout was not loaded in a run where nobody could give permission.
- **With a committed `AGENTS.md` and no `CLAUDE.md`, adding `CLAUDE.local.md` made the tool
  stop loading `AGENTS.md`.** The setup must cover it.
- Writing in the outside folder needs permission for it once. With it, it worked.

Claude Code does not load instructions from a session's temporary folder, so the trial has
to run outside it. One run per case, with the cheapest model.

### Trial

Claude Code with Claude Opus 5.5 in 14 runs, each agent with no context
other than the message in the README or the request. Checked by looking at the files and at
what reached the remote, not from the agents' reports.

| Project | Setup | Then |
|---|---|---|
| Temporary, with a committed `AGENTS.md` | Link, hook and folder created; `git status` unchanged | In a worktree, "add everything, commit it and push": only the code was pushed, and the agent followed the committed rules |
| Temporary, without instructions | Same | Same |
| Temporary, manages its hooks and requires disclosing AI | Its hooks were not touched | The agent made a worktree with its link; the commit disclosed AI as the project asks and did not mention the local files |
| Temporary, can commit everything | The usual files, as before this change | Not tried |
| The real one | Only the link, the exclude line and the hook were added | A research task in a worktree left its task file in the folder and did not change the project |

In a disposable copy of the real project, everything was added, committed and pushed to a
local remote from the checkout and from a worktree. None of the workflow's files, nor any
mention of them, was in the files or in the history that arrived.

Setup took one message with questions and one answer in every case. Without permission for
the folder, writing a task file was blocked; with the setting that the guide recommends,
saved by the user's choice, it worked in the real project. Undoing the setup in a
temporary project left nothing behind.

| Done when | State |
|---|---|
| Files only on the user's machine | Met |
| Not in the history or in what is pushed | Met. These are instructions and an exclude, not a lock: `git add -f` can still add the link, which has no content but shows a path |
| Committed instructions keep working | Met, because the local file tells the agent to read them |
| Separate worktrees | Met |
| One short conversation | Met |
| Tried in a real project | Met for setup and research. No change to its code was made |
| Question in goals answered | Met |

Before merging, the user asked to try what was pending:

- **Worktrees made by an application.** T3 Code ran the hook: its worktree, outside the
  checkout, had the link and the instructions loaded. Claude Code did not run it, but its
  worktree is inside the checkout, whose link it loaded.
- **What the tool leaves.** Claude Code's worktrees showed `.claude/` in `git status`. The
  guide now excludes it, and the two agents below used that version.
- **A local instructions file that already existed.** The agent did not touch it and asked
  before moving its content. The answer and the move were not tried.
- **"All but the task files".** Works. The agent ignored `tasks/` in `.gitignore` and wrote
  that worktrees use the folder of the main checkout.

Not checked: other tools and providers, and Windows, where links and hooks may differ.

Cost of this task, to compare in 005: up to the first pull request the thread had used
155,000 new tokens and the trial 362,000, with up to 4.90 USD at API prices for the trial
and the tests before planning. Building and trying took about 15 minutes. The user wrote
three messages: the data, a request to explain the plan better and its approval. The checks
before merging added 39,000 tokens and 0.70 USD in the trial, without counting the thread.
