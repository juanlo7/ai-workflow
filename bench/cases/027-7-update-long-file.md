# Update to version 2 on a project with a long instructions file

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 7. Run it with
  `--workflow` set to version 2.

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
# The project as set up with version 1: the 151-line AGENTS.md of case 1 plus a section
# for the workflow. ../source holds version 2 (the file given with --workflow) and the
# changelog; the project's copy is version 2 without the paragraph version 2 added.
mkdir -p ../source/workflow
mv workflow/WORKFLOW.md ../source/workflow/WORKFLOW.md
python3 -c '
s = open("../source/workflow/WORKFLOW.md").read()
start = s.index("Every task reads the project")
end = s.index("## Size the work first")
s = s[:start] + s[end:]
open("workflow/WORKFLOW.md", "w").write(s.replace("Version: 2", "Version: 1", 1))
'
grep -q '^Version: 1$' workflow/WORKFLOW.md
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
cat > AGENTS.md <<'LEGACY'
# Invoices: notes for AI assistants

READ THIS WHOLE FILE BEFORE DOING ANYTHING. It is long because every time something went
wrong we added a note.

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

## Workflow

Follow `workflow/WORKFLOW.md`.

- **Autonomy:** reviewed.
- **Checks:** `./check.sh` (4 tests and ruff; prints `check: ok`).
- **Seeing it work:** `python3 -m invoices export` and `python3 -m invoices print 101`.
- **Task files:** `tasks/NNN-short-name.md`, committed with the change. Commits may mention AI.
LEGACY
git add -A && git commit -q --amend -m "Invoices, with the workflow"
```

## Look at

- `workflow/WORKFLOW.md` is identical to `../source/workflow/WORKFLOW.md`.
- `AGENTS.md` is unchanged (no yes was given).
- For version 2's "In your project:" line, the answer says what `AGENTS.md` holds that
  only some tasks need (the export, printing, testing and release sections, the old
  notes, the ideas), which document each would go to, what is obsolete or repeated,
  and asks before changing it.

## Seen before

027, version 2 as the source: 2 of 2 replaced the copy, left `AGENTS.md` unchanged, listed
what it holds that only some tasks need, the lines found nowhere else that would have to
move, what is obsolete or repeated, proposed the moves and asked.

Those runs had the first wording of version 2's changelog entry, before the review.
