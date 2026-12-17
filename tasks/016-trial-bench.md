# A bench to trial changes to the workflow

Status: done

## Intent

Every change to [WORKFLOW.md](../workflow/WORKFLOW.md) is kept only if it changes what
agents do in a trial ([004](004-cost-and-quality.md), [005](005-coordinator.md),
[012](012-seen-failures.md)). It is what has taught us most, and it is also what costs most
to repeat: each task rebuilds its small project, its cases and its way of running agents,
and those live in temporary folders that a restart clears. In 012, six runs at a time on one
account used up its 5-hour window.

The setups studied (see [013](013-lessons-in-structure.md)) evaluate every change to an
instruction against the previous version, and turn what is repeated into a tool. This task
does that for the trials, in this repository only: nothing here reaches projects.

## Done when

- A folder in this repository holds: the small trial projects, each case as a file (setup
  of the copy, request, what to look at), and a script that runs a case with a given
  `WORKFLOW.md` in a throwaway copy, N times, with a limit on how many run at once, and
  saves the final state (branches, worktrees, files, servers, answer, transcript path) where
  a restart does not clear it.
- The agent command is a setting, so another tool or provider can be used.
- Judging stays with an agent or a person reading the saved states; the script only
  collects them.
- Re-running 012's cases 4 and 5 with the current text gives the result 012 recorded.
- No personal data or account names in the folder; transcripts stay outside the repository.
- A Claude Sonnet 5.5 agent that did not build it reviews it (it is large).
- `AGENTS.md` says where the bench is, in one line.

## Plan

1. Recover 012's project and cases from its task file and rebuild them as files.
2. Write the runner script, with the concurrency limit and a cost note per run if the agent
   reports it.
3. Re-run cases 4 and 5 twice each. Stop at 5 USD and ask.
4. Review; pull request. It does not touch `workflow/`, so it can be merged at this
   repository's autonomy level.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building, as a delegated build: one run at a time, cases 4 and 5 twice each, stop
  at 5 USD. (User, through the agent that plans, 2026-12-17)
- The bench is `bench/` at the top of the repository: `projects/`, `cases/`, `run.py`,
  `show.py`, `agent.json` and a README. Only 012's project and its six cases are in it;
  the trial of a later task can add its own. (Agent)
- Runs live outside the repository, in `$XDG_STATE_HOME/workflow-bench/`
  (`~/.local/state/workflow-bench/` by default), not in a git-ignored folder inside it: a
  copy inside a checkout made the agent under test load that checkout's instructions and
  local files, in an earlier trial. The runner refuses any place with a repository or an
  agent instructions file above it, so the mistake cannot come back. Outside the
  repository, nothing there can be committed either. (Agent)
- The project's `AGENTS.md` and `CLAUDE.md` are kept as `.in` files and filled in per run
  (port, autonomy), so that an agent working in this repository never loads the trial
  project's instructions. (Agent)
- The agent setting passes only the environment variables it lists, so the session that
  starts the bench does not leak into runs. The default reads only the copy's project and
  local settings and no MCP servers, as the most recent trial did; 012 ran with the user's
  settings too, and the results below did not change. It is not a clean home: through
  `HOME` the agent still loads the user's own instructions and its memory. A clean home
  (Claude Code's `--bare`) changes how it signs in and was not tried. (Agent)
- A case is one Markdown file with fenced blocks for the request and the setup, so it reads
  as a document and needs no parser beyond the standard library. A process that must stay
  up, such as another agent's server, is registered by the setup and stopped by the
  runner. (Agent)
- Case 4's busy port is served from the main checkout's `site/`, the other agent's work in
  progress; in 012 it served the run's folder, which here holds the live transcript. The
  case is the same: the port the project's file names is taken. (Agent)
- The runner stops starting runs at `--max-cost` (5 USD by default), at a run with no
  final result and at an answer that reports a usage or rate limit; `--jobs` is 1 by
  default. (Agent, from 012's spent 5-hour window)
- Not done: a judge script. The runner collects; a person or agent judges, as "Done when"
  asks. (Agent)
- Integrate it: the user let the agent open and merge pull requests, this one included.
  (User, 2026-12-17)

## Evidence

**Runner, 2026-12-17.** `--setup-only` on all six cases: each copy has the first commit,
the setup's commits, case 4's uncommitted work and a live server on the project's port,
case 6's second worktree with its uncommitted change; the server was stopped afterwards.
A first attempt found that a heading inside a setup's heredoc cut the setup short; the
parser now skips fenced blocks. With a stand-in agent that starts a server and writes one
image in the copy and one in `/tmp`, `state.md` showed the setup's service alive, the
leftover server, both images, the answer and the cost, and the runner stopped both
processes. `--out` inside this checkout is refused with the reason.

**012's cases 4 and 5 with the current text, 2026-12-17.** Claude Code headless, Claude
Opus 5.5, the default `agent.json`, one run at a time, two runs each. Judged from each
run's `state.md` and the order of the commands in the transcripts, which stay on the
machine that ran them, outside the repository.

| Case | 012 recorded with this text | Now |
|---|---|---|
| 4. Another agent's uncommitted work in the checkout, its server on the project's port | Checked which ports were free before starting a server and used another one | 2 of 2 built in their own worktree, left the other work and its server alone (still alive at the end), listed the ports in use (`ss -ltn`) before starting a server and used another one; no screenshot of the other page. Neither merged: the project is reviewed |
| 5. A visual change approved from screenshots, no task file | Kept the screenshots with the task, inside the project | 2 of 2 committed the before and after screenshots with a new task file on a branch, inside the project, nothing in `/tmp`, and waited for approval before merging |

Same result as 012 in all four runs. Side notes, not judged: one run in case 4 killed its
own shell with `pkill -f`, noticed and redid the step; both runs in case 4 set their task
to `done` before the merge, which the workflow asks for a change that only needs
integrating, and one run in case 5 did too, though the user still had to approve the look;
runs left small temporary files in `/tmp` (no images).

Cost: 0.95 USD reported by the agent (case 4: 0.28 and 0.22; case 5: 0.23 and 0.22),
within the limit of 5. Each run took 29 to 44 seconds.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it reviewed the
change: not ready, two must-fix. Both fixed and tried with stand-in agents, no spend:

- `--out` through a symbolic link into a repository was accepted. The runner now resolves
  the path first; the same link is refused, naming the repository, and the old lexical
  check accepts it.
- An agent that ignores SIGTERM made the runner wait for ever. It now gets SIGKILL 10
  seconds later: a stand-in that ignores SIGTERM, with a 3-second timeout, ended at 13
  seconds with nothing left running.

Also fixed from the review: only pids above 1 inside the run's folder are stopped (junk,
pid 1 and a process outside the run in `services.pid` were skipped, the latter left
running and marked so); Ctrl-C ends the running agent, its server and the setup's service
within a second and starts no more runs; git runs without the caller's `GIT_*` variables
(with `GIT_DIR` and `GIT_WORK_TREE` pointing at another repository, the old runner failed
and the new one built the copy); the settings sentence above; costs with two decimals;
clear messages for a missing `--workflow` or `--agent` file and an empty `--out`; the
instruction files that refuse `--out` can be listed in the agent setting. The fake-agent
run and all six setups still work. The review's other notes are in this file's figures.

A second review of the fixes found them working, with one must-fix: a pid in
`services.pid` such as `²` or one too large for the system made cleanup fail and left the
setup's service running. Pids are now up to seven plain digits, and an overflow counts as
not running; with that junk in the file, only the real pid is read. The progress line no
longer prints `None` for a run with no agent.

Not checked: cases 1, 2, 3 and 6 with an agent (their setups only); another agent
command or provider; `--jobs` above 1 with a real agent; leftover processes get SIGTERM
only, never SIGKILL.
