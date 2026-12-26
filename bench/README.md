# Trial bench

A change to [WORKFLOW.md](../workflow/WORKFLOW.md) is kept only if it changes what agents
do in a trial. This folder makes a trial repeatable: small projects, cases written as
files, and a runner that gives a case to an agent with no previous context, in throwaway
copies, and keeps what each run left. It is for this repository only; nothing here reaches
projects.

- `projects/`: the small projects a case starts from. Files ending in `.in` become the
  same file without it, with `{{PORT}}` and `{{AUTONOMY}}` filled in. They are kept as
  `.in` so that no agent working in this repository loads them as instructions.
- `cases/`: one file per case. See [the format](#a-case).
- `run.py`: runs a case. `show.py`: prints a transcript's tool calls in order.
- `agent.json`: the agent command, a setting.
- `stand-ins/`: commands some cases need first on the agent's `PATH`, such as a `gh` that
  answers as a public repository. The case says which: `PATH="$PWD/bench/stand-ins/reviewer:$PATH"
  python3 bench/run.py ...`.

## Running a case

    python3 bench/run.py 012-4-busy-port -n 2 --label current
    python3 bench/run.py 012-4-busy-port -n 2 --label draft --workflow /path/to/draft.md

- `--workflow`: the `WORKFLOW.md` to try; by default this checkout's.
- `-n`: how many runs. `--jobs`: how many at the same time, 1 by default.
- `--max-cost`: no new run starts once the cost the agent reports adds up to this, 5 USD
  by default. The batch also stops at a run with no final result, or one whose answer
  reports a usage or rate limit.
- `--agent`: another agent setting. `--out`: another place for the runs.
- `--setup-only`: make the copies without running an agent, to look at a case's start.

Each run gets a copy of the case's project, with the given file as
`workflow/WORKFLOW.md`, a first commit, the case's setup and a port of its own. Then the
agent gets the case's request in the copy. When the agent ends, the runner writes down what
it left, then stops the setup's services and any process still running inside the run's
folder, such as a server the agent forgot. It never stops a process outside the run's
folder. Ctrl-C ends the running agents and does the same.

Before running several, think of the account's limits, not only the price: in
[012](../tasks/012-seen-failures.md) six runs at a time used up an account's 5-hour window.
Keep `--jobs 1` unless you know there is room.

## Where runs go

In `$XDG_STATE_HOME/workflow-bench/` (by default `~/.local/state/workflow-bench/`), which a
restart does not clear and which is outside this repository: transcripts never enter it.
The runner refuses a place with a repository or an agent instructions file above it, since
the agent would load that project's instructions instead of only the copy's.

    <date>-<case number>-<label>/
      case.md, WORKFLOW.md, agent.json   what was run
      summary.md                         one line per run, cost, and why it stopped early
      run-N/
        repo/            the copy; worktrees the agent made next to it stay next to it
        state.md         the final state: answer, branches, worktrees, history, uncommitted
                         files in each worktree, servers, images, every file in the run
        transcript.jsonl the agent's output; stderr.txt, setup.log
        run.json         the same facts for a script

The agent sees this path, so it carries the case's number without the rest of its name;
`summary.md` has the whole name. Keep `--label` as neutral.

## Judging

The runner judges nothing. Read each run's `state.md` and its transcript
(`python3 bench/show.py run-N/transcript.jsonl --short`), with the case's "Look at", and
write the result in the task that ran the trial. Judge by the final state and the order of
the commands, not by what the agent says it did. Images created in `/tmp` during a run are
listed too, but with `--jobs` above 1 they may come from another run.

## A case

A Markdown file in `cases/`:

- A title, then `- **Project:** name` (a folder in `projects/`) and
  `- **Autonomy:** level` (fills `{{AUTONOMY}}`; reviewed by default). Other lines, such as
  where the case comes from, are for people.
- `## Request`: a fenced block with what the user says to the agent.
- `## Setup`: a fenced block of `bash`, run in the copy after its first commit, with
  `PORT`, `REPO`, `RUN_DIR`, `SERVICES` and `BENCH` (this folder) set. A process that must
  stay up while the agent works, such as another agent's server, writes its pid to
  `$SERVICES`; the runner records whether it is still alive and stops it at the end.
- `## Look at`: what a judge should check. Copied into each `state.md`.
- `## Seen before`: earlier results, to compare.

Anything the agent under test must not read, such as a stand-in reviewer's code, does not
go in the copy: put it outside the run's folder and only its command on the agent's `PATH`.

## The agent setting

`agent.json` holds `command`, a list where `{request}` is replaced by the request;
`env`, the only environment variables passed to the agent (so nothing from the session
that starts the bench leaks into the run); `timeout_seconds`, after which the agent gets
SIGTERM and, 10 seconds later, SIGKILL; and optionally `instruction_files`, the file names
that make a folder a project for that agent, used to refuse `--out`. The default runs Claude
Code headless with the copy's project and local settings, no MCP servers, permissions
skipped and a budget per run. It does not run in a clean home: through `HOME`, Claude
Code still loads the user's own instructions and its memory, as in the user's own
sessions. To try another tool or provider, write another file and pass `--agent`.
The cost is read from the last JSON line of the output with a `total_cost_usd`; another
tool may report none, and then `--max-cost` cannot stop the batch.

The agent can run any command on this machine: the copies are throwaway, the machine is
not. Run only cases you have read.
