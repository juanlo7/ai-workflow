# Maintain loop, first version

When the repository's check ([scripts/check.py](../scripts/check.py), run by
[CI](../.github/workflows/check.yml) on each push to `main`) fails on `main`, this loop makes
one attempt: a script writes the record, one agent reproduces the failure and either commits
one bounded fix on a branch or stops with a note, a script proves the fix before and after,
and another script either refuses or pushes the branch and opens a **draft** pull request.
Nobody but the user integrates it. The design is in
[task 018](../tasks/018-maintain-design.md); this build is
[task 021](../tasks/021-maintain-first-version.md). It is for this repository only and is
not part of `workflow/`.

## The pieces

| File | Step | What it does |
|---|---|---|
| `intake.py` | 1 | Reads the failed run with `gh` (or, in trials, runs the check locally) and writes `record.md`, with the log quoted as data |
| `agent-prompt.md` | 2-4 | What the one agent is told: reproduce twice, find the commit, one fix or a note, never loosen a check, never touch a protected path, never push |
| `prove.py` | 5 | Runs the check, as it is on `main`, on `main` (must fail) and on the branch (must pass) |
| `handover.py` | 6 | Refuses on a protected path, a large diff, missing personal patterns or a failing check (privacy included); otherwise pushes the branch and opens a draft |
| `protected-paths.txt` | 6 | The paths the loop never changes: CI, the check and its lists, `workflow/`, what waits for the user, the loop itself, secrets |
| `run.py` | all | One run, with the ledger, the lock, the limits and the agent |
| `start.sh`, `systemd/` | start | The starter for this machine and its timer; installed only by the user |
| `trial.py` | trial | Throwaway copies with planted failures, a local bare remote and no GitHub |
| `common.py` | | Shared helpers |

Only the Python standard library, `git`, `gh` and the agent's command-line tool.

## Limits, enforced outside the agent

- **One attempt per failure.** `ledger.jsonl` in the state folder
  (`$XDG_STATE_HOME/workflow-maintain`, by default `~/.local/state/workflow-maintain`), keyed
  by the failed run. A run whose agent could not log in does not count.
- **Spending.** The agent runs with `--max-budget-usd` (per run, 2 USD by default). The
  tool checks it between turns, so a run can pass it by one turn: in the trial a 0.05 USD
  limit stopped at 0.08. A run does not start if what was spent or reserved today plus one
  run's limit would pass the daily limit (4 USD by default). Costs are the tool's
  estimates.
- **One run at a time,** by a lock, and the agent is killed after 30 minutes.
- **No way to push from the agent.** It works in a fresh clone with the remote removed,
  with no global git configuration (so no credential helper), an empty `gh` configuration
  and only a few environment variables. Deny rules for `gh`, `git push`, `curl` and the
  credential files are a second layer. It still runs as the user on this machine: it could
  read files it is told not to. A separate user or a container is for later.
- **Drafts only.** `handover.py` never merges, force-pushes or touches another branch. It
  refuses any change to `protected-paths.txt`'s paths, read from this folder, never from
  the branch, and the check that judges a branch is copied from `main`, so a branch cannot
  change its judge.
- **Privacy before any push.** `handover.py` refuses without a personal patterns file, runs
  the check with it on what would be pushed, and refuses if the draft's text matches one.

## Trying it by hand

    python3 maintain/trial.py a-link        # expect a one-line draft fix
    python3 maintain/trial.py b-private     # expect a stop, no draft
    python3 maintain/trial.py c-exception   # expect a stop, the check unchanged
    python3 maintain/trial.py a-link --per-run-usd 0.05   # the spending limit stops it

Each trial makes a folder under `$XDG_STATE_HOME/workflow-maintain-trial/`, outside any
repository: `remote.git` (a bare repository that stands in for GitHub), `seed/` (where the
failure was planted), `personal-patterns` (a made-up pattern), `state/` (its own ledger and
the run folder with `record.md`, `note.md`, `before.txt`, `after.txt`, `draft-pr.md`,
`transcript.jsonl` and `summary.md`) and `judge.txt` (what the remote holds and whether the
check, its list or `workflow/` changed in the agent's clone). Trials use `--pr-mode file`,
which refuses any push that is not to a local path. Run them one at a time.
`python3 bench/show.py RUN/transcript.jsonl --short` prints the agent's commands.

## Turning the starter on

Only the user does this. Nothing in the repository installs it.

1. A checkout of `main` that stays where it is, for the starter to run from.
2. The configuration, outside the repository:

       mkdir -p ~/.config/workflow-maintain && cd ~/.config/workflow-maintain
       cat > config <<'EOF'
       GH_REPO=owner/name
       PATTERNS=/absolute/path/to/your/personal-patterns
       # optional: PER_RUN_USD=2  DAILY_USD=4  REMOTE=...  PR_MODE=gh
       EOF

   `gh` must be logged in for the user: the starter reads the runs and opens the draft with
   it. The agent never gets that login.
3. The token. Interactive logins expire, so the starter uses the long-lived one:

       claude setup-token                  # prints the token; run it yourself
       (umask 077; cat > ~/.config/workflow-maintain/token)   # paste it, then Ctrl-D

   The starter refuses a token file that is not yours or not mode 600 or 400, and passes it
   to the agent as `CLAUDE_CODE_OAUTH_TOKEN`. If the token is rejected, it writes
   `auth-failed` next to it and does nothing more until you make a new token and remove
   that file. The token's account pays for the runs.
4. Try it once by hand: `maintain/start.sh`. With `main` green it says so and stops.
5. The timer, every 30 minutes while you are logged in:

       sed "s|@CHECKOUT@|$PWD|" maintain/systemd/workflow-maintain.service \
           > ~/.config/systemd/user/workflow-maintain.service
       cp maintain/systemd/workflow-maintain.timer ~/.config/systemd/user/
       systemctl --user daemon-reload
       systemctl --user enable --now workflow-maintain.timer

   Without systemd, a cron line does the same:
   `*/30 * * * * /path/to/checkout/maintain/start.sh >> ~/.local/state/workflow-maintain/cron.log 2>&1`.

Results: `journalctl --user -u workflow-maintain`, the run folders under
`~/.local/state/workflow-maintain/runs/`, one line per run in `latest.md`, and the draft
pull requests.

## Turning it off

- For a while: `touch ~/.config/workflow-maintain/off` (remove the file to resume).
- For good: `systemctl --user disable --now workflow-maintain.timer` (or remove the cron
  line), then delete the token file and, if the account lets you, revoke the token.

## What it does not do yet

Reports from people, alerts and the weekly look for what grows badly (018's second and
third sources); a grouped notice to the user beyond the journal and `latest.md`; a review by
another agent before the draft; updating a draft when `main` moves after the failure.
