# AI workflow

This repository contains a workflow for building software with AI agents, and is
developed using it.

Follow [workflow/WORKFLOW.md](workflow/WORKFLOW.md) as it is on `main`: a change to it
applies once merged, not while it is being built. Read
[docs/philosophy.md](docs/philosophy.md) before design decisions and
[docs/goals.md](docs/goals.md) for the current state.

- **Autonomy:** autonomous. Merging a change to `workflow/`, `docs/local-files.md` or the
  README's setup or update message publishes it to every project that sets up or updates,
  and a revert does not reach the copies already made, so an agent merges it only after
  the review and once the checks pass, and says in the hand-over that it was published.
- **Task files:** in `tasks/`, committed with the change.
- **Language:** English in the repository. Reply in the user's language.
- **Changes:** one branch and pull request per task or small change. Commits made with an agent
  include its co-author line.
- **Checks:** `python3 scripts/check.py` must pass before a commit: links and anchors
  resolve, task files have a valid status and their sections, `workflow/` names nothing
  from `scripts/workflow-names.txt`, nothing private is added, and a change to what
  projects receive raises the version in `WORKFLOW.md` and adds its entry to
  [CHANGELOG.md](CHANGELOG.md), saying what a project must change in its own file. It runs
  on pull requests and as a pre-commit hook (`scripts/pre-commit` says how to install it).
  By judgment: documents do not contradict each other, and an agent with no previous
  context can follow any instruction that changed.
- **Trials:** the projects, cases and runner for trying a change to `workflow/` are in
  [bench/](bench/README.md).
- **Maintain:** work that starts without the user, once the user turns its starter on.
  Starts it: CI's run of `scripts/check.py` failing on `main`. Limits: one attempt per
  failure, 2 USD per run and 4 USD per day by default, one run at a time, in a sandbox.
  Ends in: a draft pull request that changes only the paths it allows, or a note.
  Nothing is integrated, released or posted elsewhere by it, and agents do not integrate
  its drafts: the user does. Details in [maintain/](maintain/README.md).
- **Never commit** anything from `private/` or personal data.
- **Keep the core generic.** `workflow/` must not mention this repository, a specific
  provider or a specific tool.

## Agents

- **Builds:** Claude Opus 5.5. Every task in its own worktree, never in the main checkout,
  with or without a coordinator.
- **Reviews:** Claude Sonnet 5.5, an agent that did not build it. Always for changes to
  `workflow/`, the README's setup message or the philosophy, before the pull request;
  otherwise when the change is risky or large.
- **Coordinator:** only when the user asks for several tasks at once. It does not build.
- **Accounts:** each person's own, in local instructions that are never committed. If you
  have none, use the account you run on.
