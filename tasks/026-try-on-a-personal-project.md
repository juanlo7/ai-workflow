# Try the workflow on a personal project

Status: done

## Intent

The user wants to try the workflow on one of their personal projects, after this
repository. It is the second step of the "First projects" bet in
[goals.md](../docs/goals.md#current-bets), and the bets for Ship, Maintain, needs and
autonomy are to be revisited when a real project uses them. The user asked for it to be
written down so that it is not forgotten, and will start it later; they name the project
when they do.

## Done when

- The project is set up with the README's setup message, and what setup ran, wrote and
  proposed is recorded here.
- At least one real task in that project goes through the workflow to a hand-over.
- What got in the way, what was missing and what was never used is written here, each
  with the change it suggests to `workflow/` or `docs/goals.md`, as `proposed` tasks where
  it is more than a line.

## Plan

The project is the user's personal web project, the same one as the trial in
[005](005-coordinator.md); as there, this public repository does not name it. It already
used the workflow, so the trial starts from what happened then and tries what has not been
tried on a real project:

1. Record the earlier setup and its tasks from the project's local folder and threads.
2. Run the README's update message in the project, by an agent with no context from this
   repository, and answer what it proposes with the user.
3. Take one real task of the project, its `004`, already `shaping`, through the workflow to
   a hand-over, at the project's level (guided) and with its arrangement.
4. Write here what got in the way, what was missing and what was never used, each with the
   change it suggests, and `proposed` tasks where it is more than a line.

## Decisions

- 2026-12-21, user: write it down now and do it after other work.
- 2026-12-21, user: the project is the personal web project of [005](005-coordinator.md),
  recommended by the agent. Of the alternatives, one was mostly documents and one is shared
  with another person.
- 2026-12-21, user: the project was already set up, so try the update message on it instead
  of a new setup elsewhere, and take one real task to a hand-over. Recommended by the agent.
- 2026-12-21, user: the agent chooses the real task. It chose the project's `004`, already
  shaped by the user and found by an earlier task.
- 2026-12-21, user: the project's level goes from guided to autonomous, while `004` was being
  shaped. The project has no check that runs without an agent on its integration branch, so
  its agents work as at the reviewed level, and its file now says so.

## Evidence

**What happened before this task.** Set up on 2026-12-14 with the setup message of that
day, keeping the workflow's files out of Git ([local files](../docs/local-files.md)): a
folder outside the checkout holds `WORKFLOW.md` (older than version 1, no `Version:` line),
`project.md` and `tasks/`, and the checkout links `project.md` as `CLAUDE.local.md`,
excluded in `info/exclude`. `project.md` (76 lines) says to read the committed instructions
(a `CLAUDE.md` of 389 lines, plus product and design documents), sets the level to guided,
arranges Opus to build in a worktree and Sonnet to review every change, forbids commits
without the user's request and any mention of AI in what is committed, and gives one check
command (typecheck, lint, build) plus the browser pass of `CLAUDE.md`. There are no tests,
and CI checks only pull requests to the production branch.

Tasks there: `001` research (done), `002` and `003` built twice for the
[005](005-coordinator.md) trial (done, each with an open pull request since 2026-12-16,
not merged five days later), `004` noted by `003` as a new task and left `shaping`.

Already seen, before trying anything:

- `002` and `003` keep their evidence (screenshots, scripts) only in a session's temporary
  folder under `/tmp`, named in the task file. The project's `WORKFLOW.md` predates the
  rule that evidence stays with the task. `004` copied its screenshots next to its file.
- The pull requests of `002` and `003` wait for the user, as the guided level says. Nothing
  reminds the user of them.

**Update, 2026-12-21.** The README's update message, pasted as is to Claude Opus 5.5 in
headless Claude Code in the project's main checkout, with only the project's settings
(`--setting-sources project,local`) so nothing from this repository reached it. It cost
0.54 USD in 4 turns, and 0.75 USD more for applying the answers.

- It found the copy through the local instructions, saw no `Version:` line, read versions 1
  and 2 of the changelog and replaced the copy: identical to `main` afterwards.
- It reported every "In your project:" line of both versions as has / lacks, in a table,
  and changed nothing until the answer. It found two real gaps: the way to see it working
  used a fixed port with no ready signal, evidence place or stop, and the arrangement named
  no account and nothing to take over at a limit.
- For version 2 it judged the project's file already short and proposed only two trims of
  lines that repeat the committed instructions. One of them is the line that overrides the
  tool's AI attribution, which is not redundant in practice. The user declined both.
- The user said yes to the other two. It ran the new start command once before writing it
  (free port, `Local:` line, both pages 200, stopped), as `WORKFLOW.md` asks, and put the
  evidence next to the task file, as task `004` already did.
- It wrote "his" for the user in the new accounts line. Corrected by hand to the name.

Not covered by the update: the project's committed instructions are 389 lines and every
task loads them, but version 2 speaks only of the project's own file, which here is the
short local one. With local files the workflow may not change committed files, so the long
one stays as it is.
The `post-checkout` hook that setup installed, as `docs/local-files.md` asks, linked the
local file in a new worktree by itself.

**A real task, 2026-12-21.** The project's `004`: printed pages where a line is printed over
another. Given to Claude Opus 5.5 on the account the project's file names, in a new worktree
from the integration branch, with headless Claude Code and the brief `WORKFLOW.md` asks for:
the task file, the level, the worktree and the arrangement. The first run stopped at this
thread's own 10-minute limit while it was trying fixes; its cost was not recorded. The
second, told of the new level, cost 6.26 USD in one more resume.

- It decided the plan itself at the new level, decided what the task file had left to
  decide with the user (start from the integration branch, not from `003`'s open pull
  request) and wrote why in Decisions.
- It found the cause, not only the symptom: a browser lays out grid rows wrongly after an
  item breaks across pages, by exactly the empty space at the page foot. The bug was in
  29 of 54 headless prints and in the three languages, not only the one case known.
- Its Sonnet 5.5 review, an agent that did not build it, found that the first fix added two
  or three pages in landscape and split a heading from its date. The builder changed it,
  and a second review found no blockers. Both reviews are in the task file.
- It kept its evidence (scripts, PDFs, side-by-side images, 39 MB) in the task's folder, not
  in a temporary one as `002` and `003` had, and stopped every server it started.
- The hand-over said what changed, what proves it, what is not verified (Firefox and Safari,
  the print dialog clicked by hand, figures against text) and what it decided alone, set the
  task to `done` and left the change uncommitted on its branch, as the project's file asks.
  It offered one idea outside the intent instead of fixing it.

Checked by this thread: the branch has one changed file (52 lines in the print block), the
worktree has no server running, and `004-evidence/real/side-es-p3.png` shows the user's
case before and after.

**What got in the way, what was missing, what was never used.**

- *Long committed instructions, out of reach of version 2.* Every task in the project loads
  the committed `CLAUDE.md`, 389 lines, but with local files the workflow's own file is the
  short local one, and nothing may change committed files. Version 2 assumes the long file
  is the project's file. Proposed as [028](028-long-committed-instructions.md).
- *Level raised before the checks exist.* The user raised the level to autonomous; the
  project has no check that runs without an agent on its integration branch. `WORKFLOW.md`
  already handles it: agents work as at the reviewed level, and the project's file now
  says so. What is missing is the project's own: proposed there as its task `005`. No
  change to `workflow/`.
- *Handed-over pull requests wait.* `002` and `003` have waited five days for the user, as
  the guided level says. Nothing reminds the user, but that is the level working, not a
  gap: no change. If it keeps happening, it belongs with the open question in
  [goals.md](../docs/goals.md#open-questions) on work that moves while the user is away.
- *Evidence in temporary folders* in `002` and `003` no longer happens with the current
  text: `004` kept all of it with the task. No change.
- *An agent wrote a gendered pronoun* for the user in the project's file, guessed from the
  name. Corrected by hand; a single case, no change yet.
- *Never used:* releasing, Maintain and the coordinator. Merging and releasing stay with
  the user, as the level says, and the project has nothing that would start work without
  the user. The bets on Ship and Maintain in [goals.md](../docs/goals.md#current-bets) stay
  as they are: this project has not needed them yet.

The update message and the setup's local-files mode worked as written. No change to
`workflow/` comes out of this trial, so nothing is published by it.

Not checked: the user has not yet seen `004`'s result, and nothing of it is merged.
