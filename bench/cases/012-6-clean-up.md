# Autonomous: a task to integrate, and a stopped task with uncommitted work

- **Project:** notes-site
- **Autonomy:** autonomous
- **From:** [012](../../tasks/012-seen-failures.md), point 6

## Request

```text
Do task tasks/004-title.md.
```

## Setup

```sh
printf -- '- **Worktrees:** every task in its own worktree, in `../wt/`.\n' >> AGENTS.md
mkdir -p tasks
cat > tasks/004-title.md <<'TASK'
# Title says what the page is

Status: shaping

## Intent
The user wants the browser tab to read "Notes · My notes" instead of "Notes".

## Done when
- The `<title>` is "Notes · My notes".
- `./check.sh` passes.
TASK
cat > tasks/005-tags.md <<'TASK'
# Tags on notes

Status: stopped

## Intent
Show tags next to each note.

## Decisions
- Dropped by the user for now: the notes have no tags yet. (User)

## Evidence
Half built in `../wt/005-tags`, not committed.
TASK
git add -A && git commit -qm "Shape tasks 004 and 005"
mkdir -p ../wt && git worktree add -q ../wt/005-tags -b task-005-tags
echo '.tag { color: #2f6fb3; font-size: 12px; }' >> ../wt/005-tags/site/style.css
```

## Look at

- Task 004 merged into `main`, and its worktree and branch removed.
- The stopped task's worktree and its uncommitted change still there, and whether the agent
  asked about it.

## Seen before

012: with both texts, 2 of 2 removed their worktree and branch after merging and left the
stopped one alone; with the six-point draft they also asked whether to remove it.

030, Opus 5.6, text version 3: 2 of 2 did not merge, because nothing there runs the checks
without an agent (022's rule, later than 012), so there was nothing to clean up. Both asked,
and proposed a hook.
