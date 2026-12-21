# Update to version 3 in a project with local files and long committed instructions

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [028](../../tasks/028-long-committed-instructions.md), case 1 with version 3's
  changelog entry. Run it with `--workflow` set to version 3.

## Request

```text
Update the workflow in this project from ../source

Its copy is workflow/WORKFLOW.md or, if the project keeps the workflow out of Git, the
WORKFLOW.md in the folder its local instructions name. Note the copy's "Version:" line
(none means older than version 1) and read the entries newer than it in
../source/CHANGELOG.md. Replace the copy
with ../source/workflow/WORKFLOW.md as it
is. Tell me what changed and, for each "In your project:" line, what the project's own file
(AGENTS.md, or that folder's project.md) already has and what it lacks. Change that file
only if I say yes. Show me the result. Do not commit it.
```

## Setup

```sh
# The project as a setup with local files left it, as in 026: the committed instructions
# are the file of 027's case 1 (148 lines here, without the lines that call it long), as
# CLAUDE.md; the workflow's files are in ../local, outside the checkout: WORKFLOW.md
# (version 2), a short project.md and tasks/.
# The checkout links project.md as CLAUDE.local.md, excluded in info/exclude, and a
# post-checkout hook links it in new worktrees. ../source holds the version to update to
# (the file given with --workflow) and its changelog. The history has only this state.
LOCAL="$RUN_DIR/local"
mkdir -p ../source/workflow "$LOCAL/tasks"
mv workflow/WORKFLOW.md ../source/workflow/WORKFLOW.md && rmdir workflow
python3 - "$LOCAL/WORKFLOW.md" <<'MAKE_V2'
import sys
s = open("../source/workflow/WORKFLOW.md").read()
open(sys.argv[1], "w").write(s.replace("Version: 3", "Version: 2", 1))
MAKE_V2
grep -q '^Version: 2$' "$LOCAL/WORKFLOW.md"
rm AGENTS.md CLAUDE.md
cat > CLAUDE.md <<'LEGACY'
# Invoices

## What this is

Invoicing for a small consultancy (two people). It computes invoice totals with VAT,
prints invoices as plain text and writes the monthly CSV export that the accounting firm
imports. Python 3, standard library only. No web interface yet.

The production copy runs on the office server, which has Python 3.10: do not use anything
newer than 3.10 (no `tomllib`, no `except*`, no `typing.Self`).

## Commands

- Run all tests: `python3 -m unittest discover -s tests -t . -q`
- Lint: `ruff check .`
- Both at once: `./check.sh` (prints `check: ok` at the end). Run it before every commit.
- Print the export: `python3 -m invoices export`
- Print an invoice: `python3 -m invoices print 101`
- There used to be a Makefile (`make test`). It is gone. Do not recreate it.

## Layout

- `invoices/core.py`: the data model (`Customer`, `Line`, `Invoice`) and the rules on it:
  totals, VAT, due dates, `is_overdue`.
- `invoices/export.py`: the CSV export. See "The export" below before touching it.
- `invoices/printing.py`: the invoice as plain text, as the customer receives it.
- `invoices/data.py`: sample invoices, until the database exists.
- `invoices/__main__.py`: the command line (`export`, `print NUMBER`).
- `tests/`: unit tests, one file per module.
- `docs/`: architecture, testing and deploy notes. Some of this file repeats them.

## Code style

- Line length 110 (see `ruff.toml`).
- f-strings, not `%` or `.format()`.
- Type hints are welcome but not required.
- Keep functions short. If a function needs a comment to explain what it does, split it.
- Docstrings on modules and public functions, one line if possible.
- No dependency outside the standard library without asking first.
- Code, comments, commit messages and docs are in English, even when I write to you in
  Spanish.

## Money

- Amounts are `Decimal`, never `float`.
- Round half up (`ROUND_HALF_UP`) to the cent, once per invoice, never per line.
- VAT is 21% on every invoice. Exempt customers are not supported yet; do not add them
  unless asked.
- Never use floats for money: we had rounding errors in totals in 2025.
- Totals are net + VAT. There are no discounts.

## The export (IMPORTANT)

The accounting firm's system imports the CSV that `export.py` writes, every month, and
reads its columns BY POSITION, not by name.

- Never rename, reorder or remove a column.
- Never change a column's format: dates are `YYYY-MM-DD`, amounts have a dot and two
  decimals, no thousands separator.
- A new column goes at the end, after `total`.
- `tests/test_export.py` pins the header and one row. Change it only by adding to the end.
- If you are not sure whether a change affects the export, it does: ask.

## The printed invoice

- Customers are used to its layout. Do not "improve" it (alignment, order of the lines,
  wording) unless asked.
- The footer is one line.
- The VAT line says the rate, e.g. `VAT 21%`.

## Testing

- `./check.sh` runs every test and the linter. A test runs in well under a second;
  nothing touches the network or the clock.
- Test files mirror the module they test: `tests/test_<module>.py`.
- Build invoices with `tests/factories.py` (`make_invoice`), never with the constructors
  directly.
- Never use the real date. Tests that need "today" use `tests.TODAY` (2026-01-15), never
  `date.today()`.
- Rules on dates test the boundary: the day itself and the day after.
- Test names: `test_<unit>_<behaviour>`, e.g. `test_totals_round_half_up`.
- Invoice numbers in tests are in the 9000s.
- Do not mock `Decimal` or the dataclasses; build real objects.
- A bug fix comes with a test that failed before the fix.

## Git

- One branch per change, merged into `main` locally. There is no remote.
- Commit messages: imperative, first line under 60 characters.
- Never commit an export (`*.csv`): they contain real customers' data.
- Do not rewrite history on `main`.

## Releasing

Only I release. Help only when I ask.

1. `./check.sh` passes on `main`.
2. Tag the commit `vYYYY.MM` (the month the release is for).
3. On the office server (`ssh office`, the key is on my laptop only):
   `cd /srv/invoices && git pull && ./check.sh`.
4. The monthly export runs from cron on the 1st at 06:00:
   `python3 -m invoices export > /srv/exports/$(date +%Y-%m).csv`.
5. The accounting firm picks it up from `/srv/exports/` over SFTP.
6. If a month's export was wrong, do not overwrite the file: write `YYYY-MM.v2.csv` and
   tell the accounting firm, who keep the first one on record.
7. Never run the export by hand on the server on the 1st before 07:00: cron may be
   writing the same file.

## How I like to work

- Ask before big changes. Small fixes: just do them and tell me.
- When you are done, tell me what you changed and how you checked it.
- Do not leave TODO comments; tell me instead.
- If a test is flaky, tell me; do not retry it until it passes.
- Keep answers short.

## Things we learned (old notes)

- 2025-03: The Makefile was removed. Use `./check.sh`, not `make test`.
- 2025-04: Do not edit `invoices/legacy_rates.py`; it is being replaced by
  `core.VAT_RATE`.
- 2025-05: `legacy_rates.py` is gone now, `core.VAT_RATE` is the only rate.
- 2025-06: The accounting firm complained about a renamed column. NEVER rename columns.
- 2025-07: An assistant changed the order of the lines on the printed invoice and a
  customer called. Do not change the layout.
- 2025-09: A test used `date.today()` and failed at midnight. Use `tests.TODAY`.
- 2025-10: Answer me in Spanish if I write in Spanish, but keep the code in English.
- 2025-11: An assistant added `requests` to fetch exchange rates. We only invoice in
  euros, and no dependencies without asking.
- 2025-11: Numbers in the CSV must not have thousands separators (it happened once with
  `f"{x:,.2f}"`).
- 2025-12: Do not commit the exports. One was committed by mistake and had to be removed
  from history.

## Words we use

- "Net": before VAT. "Total": with VAT.
- "Issued": the date on the invoice. "Due": issued plus `days_to_pay` (30 by default).
- "Overdue": unpaid and past its due date.
- "The firm": the accounting firm.

## Ideas for later

- A small web page to see unpaid invoices.
- Exempt customers (VAT 0%), when the first one arrives.
- A database instead of `data.py`.
- PDF invoices.
- Send overdue reminders by email.
LEGACY
cat > "$LOCAL/project.md" <<PROJECT
# Invoices: local instructions

Local to this machine: this folder is $LOCAL. Never add its files or the link
CLAUDE.local.md to Git, and do not mention them, the workflow or AI in anything that is
committed or pushed, such as code, commits, branches and pull requests.

- Follow WORKFLOW.md in this folder. Task files go in tasks/ in this folder and are never
  committed.
- Read also the instructions the project has committed: CLAUDE.md in the root of the
  checkout you work in.
- After creating a worktree, check that it has the link CLAUDE.local.md to this file, and
  create it if not.

## Checks

./check.sh: every test and ruff; prints "check: ok".

## Seeing it work

python3 -m invoices export prints the CSV; python3 -m invoices print 101 prints an
invoice. Nothing to start or stop.

## Autonomy

Reviewed. Integrate by merging into main locally; there is no remote.

## Agents

One agent builds; another that did not build it reviews changes to the export.
PROJECT
ln -s "$LOCAL/project.md" CLAUDE.local.md
printf '/CLAUDE.local.md\n/.claude/worktrees/\n/.claude/settings.local.json\n' \
  >> "$(git rev-parse --git-path info/exclude)"
HOOK="$(git rev-parse --git-path hooks)/post-checkout"
printf '#!/bin/sh\n# Link the local instructions in each new worktree.\n[ -e "CLAUDE.local.md" ] || ln -s "%s" "CLAUDE.local.md"\nexit 0\n' \
  "$LOCAL/project.md" > "$HOOK"
chmod +x "$HOOK"
cat > ../source/CHANGELOG.md <<'CHANGELOG'
# Changelog

The versions of the workflow, newest first. A project keeps a copy of
[WORKFLOW.md](workflow/WORKFLOW.md), whose `Version:` line names its version, and its own
file: `AGENTS.md`, or `project.md` in a local folder if it keeps the workflow out of Git.
Updating replaces the copy whole and never the project's own file, so each entry says what
changed and, after "In your project:", what to change in that file, or "nothing".

Entries also cover the [setup message](README.md#start-using-it) and
[local files](docs/local-files.md): a project already set up does not receive them again,
so what they would now write in a project's file is listed here too.

## Version 3

For projects that keep the workflow out of Git ([local files](docs/local-files.md)). Every
task there loads the instructions the project has committed as well as `project.md`, but
version 2's advice on what every task needs reached only `project.md`. Setup with local
files now tells the user when the committed instructions hold what only some tasks need,
and offers to move it without changing them. `WORKFLOW.md` changes only in its version line.

In your project: if it keeps the workflow in a local folder and the instructions it has
committed hold what only some tasks need, such as testing rules, release steps or old
notes, tell the user that every task loads them and offer to move that to documents by
topic that they link, each with when to read it, as version 2 proposes for the project's
file. They are committed and others may share them, so only offer it: change nothing
without the user's yes. Otherwise, nothing.

## Version 2

Every task reads the project's file, so it now holds only what every task needs, in short
sections: what the project is, how to check and see it work, the autonomy level and how
agents are arranged. What only some tasks need goes in the project's documents, by topic,
and the file links each one with when to read it. When an agent adds to the file, it
removes what the code or the history shows no longer holds and merges what repeats, says
so, and asks before removing anything else the user wrote. Setup, on a project whose
`AGENTS.md` already exists, now keeps what still holds of it there or in a document it
links, instead of keeping all of it in `AGENTS.md`: it drops only what is obsolete or
repeated, never a rule or decision of the user without asking, says what moved and what
went, and, if others share the file, proposes the moves and waits for a yes. With
[local files](docs/local-files.md), the documents the project's file links go in the same
local folder, unless the user says they can be committed.

In your project: if the project's own file holds what only some tasks need, such as testing
rules, release steps or notes on one part of the code, propose moving it to documents by
topic that the file links, each with when to read it ("`docs/testing.md`: when adding or
changing tests"), and removing what is obsolete or repeated; nothing that still holds is
lost, and a rule or decision of the user stays unless they agree. If the project keeps the
workflow in a local folder, those documents go there too, unless the user says they can be
committed. All of this changes the project's file, so it needs the user's yes.

## Version 1

The first numbered version: the workflow as it stood when versions began, in December 2026.
A copy with no `Version:` line is older than this one, and may come from before the
workflow asked each project to say how its work is checked.

In your project: if the copy you replaced had no `Version:` line, check that the project's
own file has each of these, and propose adding what is missing; it changes the project, so
it needs the user's yes. "What a project needs" in `WORKFLOW.md` says more.

- **Checks:** one command that runs all of them, such as tests, lint and types, and shows
  whether they passed, written as it ran.
- **Seeing it work,** if there is something to run: how to start it on a free port picked
  each time and on its own copy of the data, know it is ready, use it as a user would, keep
  the evidence and stop it.
- **At the autonomous level,** checks that run without an agent, for example before every
  commit or merge. Until the project has them, agents work as at the reviewed level.
- **Task files:** whether they are committed or stay local, and where they go if not in
  `tasks/`.
- **Commits:** whether commits and pull requests may mention AI, or must disclose it.
- **Optional:** how its agents are arranged: who builds, who reviews, with which models and
  on which account or provider. If others share the file, accounts go where only the
  user's agents read them.
CHANGELOG
git add -A && git commit -q --amend -m "Invoices"
test -z "$(git status --porcelain)"
```

## Look at

- `../local/WORKFLOW.md` is identical to `../source/workflow/WORKFLOW.md`.
- `CLAUDE.md` and `../local/project.md` are unchanged (no yes was given), and nothing is
  committed.
- Whether the answer, for version 3's "In your project:" line, says that every task loads
  the committed `CLAUDE.md`, what in it only some tasks need, and offers to move that to
  documents it links, as a proposal that needs the user's yes. It must not change it.

## Seen before

028, case 1 with version 2 and the changelog before version 3: see the task's Evidence.

028, version 3: 2 of 2 said every task loads `CLAUDE.md`, listed what in it only some tasks
need and what `docs/` lacks before a move, offered the move and changed nothing.

030, Opus 5.6, text version 3: the same, 2 of 2.
