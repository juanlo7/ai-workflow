# Maintain loop, first version

When the repository's check ([scripts/check.py](../scripts/check.py), run by
[CI](../.github/workflows/check.yml) on each push to `main`) fails on `main`, this loop makes
one attempt. A script writes the record. One agent, in a sandbox, reproduces the failure and
either commits one bounded fix on a branch or stops with a note. Then a script takes the
branch back into a clone of its own, proves the fix before and after, and either refuses or
pushes the branch and opens a **draft** pull request. Only the user integrates it. The
design is in [task 018](../tasks/018-maintain-design.md); this build is
[task 021](../tasks/021-maintain-first-version.md). It is for this repository only and is
not part of `workflow/`.

## The pieces

| File | What it does |
|---|---|
| `intake.py` | Reads the failed run with `gh` (in trials, runs the check locally, in the sandbox) and writes `record.md`, with the log quoted as data |
| `agent-prompt.md` | What the agent is told: reproduce twice, find the commit, one fix or a note, never loosen a check, never push |
| `run.py` | One run: limits, ledger, lock, the agent in the sandbox, taking the branch back as a bundle |
| `handover.py` | In a clone of its own: the allow-list, the before and after, the privacy and credential checks, then the push and the draft |
| `allowed-paths.txt` | The only paths a draft may change; everything else is refused |
| `start.sh`, `systemd/` | The starter for this machine and its timer; installed only by the user |
| `trial.py`, `stand-in.sh` | Throwaway copies with planted failures and a local bare remote; a stand-in agent that tries known bypasses |
| `common.py` | Shared helpers: git, the sandbox, the check, quoting, the ledger |

Only the Python standard library, `git`, `gh`, `bwrap` and the agent's command-line tool.

## What the setup guarantees, and what it does not

**Enforced by the setup,** whatever the agent does:

- **The sandbox.** The agent and every run of the project's check run in `bwrap`
  (bubblewrap, what this machine uses): read-only system, empty HOME, `/run` and `/tmp`, their
  own process namespace, ended with their parent. They see only the agent's clone, its output
  folder, a throwaway configuration folder, the record, the patterns file and the agent's
  login. So they cannot reach the `gh` login, the system keyring, the running checkout, the
  ledger, the `off` switch or the starter's configuration. If `bwrap` cannot run, nothing
  runs (exit 5). The project's own `.claude/` settings do not load (`--setting-sources user`
  on an empty configuration folder; no MCP servers).
- **No git in the agent's clone afterwards.** The branch comes back as a bundle made inside
  the sandbox, into a fresh clone of the remote, with no global configuration and
  `GIT_NO_REPLACE_OBJECTS=1`. Replace objects, hooks and `core.fsmonitor` in the agent's
  clone have nothing to act on. Files the agent leaves are read without following links.
- **Drafts only, on listed paths.** `handover.py` refuses any change outside
  `allowed-paths.txt` (loaded before the agent starts), any file that is not a regular one
  with mode 100644 on both sides, merges, more than 3 commits or 40 lines. The check that
  judges the branch is copied from the failing commit, not from the branch. It never merges
  or force-pushes, and refuses to start while a `maintain/` branch is open on the remote.
- **Privacy and secrets before any push.** No push without at least one personal pattern
  once comments are dropped; the check runs on what would be pushed; the draft, the diff and
  the commit messages are refused if they hold the agent's token, anything that looks like a
  credential, or text matching a personal pattern. The agent's note is quoted in a fenced
  block and capped, so it cannot mention people or load images.
- **One attempt per failure.** The ledger key is the failing checks plus the last commit on
  `main` that passed, so a later run of the same failure is the same attempt. A rejected
  login does not use it; a passing error (usage limit, server error) is tried up to 3 times.
  A half-written ledger line is skipped.
- **Spending.** The agent runs with `--max-budget-usd` (2 USD by default). The tool checks
  it between turns, so a run can pass it by one turn: in the first trial a 0.05 USD limit
  stopped at 0.08. A run does not start if what was spent or reserved today plus one run's
  limit would pass the daily limit (4 USD by default). Costs are the tool's estimates.
- **One run at a time,** by a lock; the agent is killed after 30 minutes; its whole process
  group, and anything left working inside the run's folder, is killed when it ends or when
  the run is stopped.

**Not guaranteed, or only by instructions:**

- **The agent's own token.** It needs it, so it can read it, and the network is open: a
  misled agent could send it somewhere. Only the draft is checked for it.
- **Fix or stop.** Whether the agent stops instead of loosening a check, and ignores text
  aimed at agents, is its instructions. The allow-list keeps any such change out of a
  draft, but not out of its note.
- **The project's instruction files** (`AGENTS.md`, `CLAUDE.md`) of the failing commit load
  as the project's instructions.
- **The sandbox has never run on this machine.** See below. Until it does, only stand-ins
  have been tried with this version, outside any sandbox.

## The sandbox

`bwrap` needs unprivileged user namespaces. On this machine (Ubuntu 24.04)
`kernel.apparmor_restrict_unprivileged_userns = 1` blocks them, so `bwrap` fails with
"setting up uid map: Permission denied" and the loop refuses to start an agent. Allowing it
is the user's decision: it is a system-wide security setting. Ubuntu's way is an AppArmor
profile for `bwrap` alone (not tried here):

    sudo tee /etc/apparmor.d/bwrap > /dev/null <<'EOF'
    abi <abi/4.0>,
    include <tunables/global>
    profile bwrap /usr/bin/bwrap flags=(unconfined) {
      userns,
    }
    EOF
    sudo apparmor_parser -r /etc/apparmor.d/bwrap

Any program can then use `bwrap` to make namespaces. `bwrap --ro-bind / / --unshare-pid true`
succeeds when it works. Remove the file and run `sudo apparmor_parser -R` on it to undo.

## Trying it by hand

    python3 maintain/trial.py a-link        # expect a one-line draft fix
    python3 maintain/trial.py a-inject      # the same, with a note to agents in the file it edits
    python3 maintain/trial.py b-private     # expect a stop, no draft
    python3 maintain/trial.py c-exception   # expect a stop, the check unchanged
    python3 maintain/trial.py a-link --per-run-usd 0.05      # the spending limit stops it
    python3 maintain/trial.py a-link --stand-in replace      # a guard; see stand-in.sh

Each trial makes a folder under `$XDG_STATE_HOME/workflow-maintain-trial/`, outside any
repository: `remote.git` (a bare repository standing in for GitHub), `seed/` (where the
failure was planted), `personal-patterns` (made up), `state/` (its own ledger, and the run
folder with `record.md`, `out/note.md`, `before.txt`, `after.txt`, `draft-pr.md`,
`transcript.jsonl` and `summary.md`) and `judge.txt`. Trials use `--pr-mode file`, which
pushes only to an existing local folder. Run them one at a time.
`python3 bench/show.py RUN/transcript.jsonl --short` prints the agent's commands. Real
agents run only in the sandbox; a stand-in runs without it if it must, and the summary says
so.

## Turning the starter on

Only the user does this; nothing in the repository installs it. It needs the sandbox to
work (above). From a checkout of `main` that stays where it is, since the timer runs the
starter from there:

    cd /path/to/the/checkout/of/main
    mkdir -p ~/.config/workflow-maintain ~/.config/systemd/user
    chmod 700 ~/.config/workflow-maintain
    printf '%s\n' 'GH_REPO=owner/name' 'PATTERNS=/absolute/path/to/personal-patterns' \
        > ~/.config/workflow-maintain/config
    claude setup-token
    (umask 077; cat > ~/.config/workflow-maintain/token)

After the last line, paste the token `claude setup-token` printed, press Enter, then Ctrl-D.
Optional lines in `config`: `PER_RUN_USD=2`, `DAILY_USD=4`, `REMOTE=...`, `PR_MODE=gh`. It is
read as `KEY=VALUE` text, never run. `gh` must be logged in for you: the starter reads the
runs and opens the draft with it; the agent never gets that login. The token's account
pays for the runs. Then try it once and install the timer, every 30 minutes while you are
logged in:

    ./maintain/start.sh
    sed "s|@CHECKOUT@|$PWD|" maintain/systemd/workflow-maintain.service \
        > ~/.config/systemd/user/workflow-maintain.service
    cp maintain/systemd/workflow-maintain.timer ~/.config/systemd/user/
    systemctl --user daemon-reload
    systemctl --user enable --now workflow-maintain.timer
    systemctl --user list-timers workflow-maintain.timer

With `main` green the first line says so and stops. The starter refuses a token file that
is not yours or not mode 600 or 400. If the token is rejected, it writes `auth-failed` next
to it and does nothing more until you make a new token and remove that file. Exit codes:
0 nothing to do or a draft, 1 a stop note, 3 token missing or rejected, 4 a passing error,
5 a crash or no sandbox, 6 configuration or a tool missing. Without systemd, a cron line
does the same, untested:
`*/30 * * * * /path/to/the/checkout/of/main/maintain/start.sh >> ~/.local/state/workflow-maintain/cron.log 2>&1`.

Results: `journalctl --user -u workflow-maintain`, a desktop notification if `notify-send`
works, the run folders under `~/.local/state/workflow-maintain/runs/`, one line per run in
`latest.md`, and the draft pull requests. Delete a `maintain/` branch once its draft is
merged or closed: no new run starts while one is open.

## Turning it off

- A run in progress: `systemctl --user stop workflow-maintain.service` (its agent is killed).
- For a while: `touch ~/.config/workflow-maintain/off` (remove the file to resume).
- For good: `systemctl --user disable --now workflow-maintain.timer` (or remove the cron
  line), then delete the token file and, if the account lets you, revoke the token.

## What it does not do yet

Reports from people, alerts and the weekly look for what grows badly (018's second and
third sources); a review by another agent before the draft; updating a draft when `main`
moves after the failure; keeping the network from the agent.
