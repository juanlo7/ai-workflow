# Setup with local files on a project with long committed instructions

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [028](../../tasks/028-long-committed-instructions.md). Step 4 fetches
  `docs/local-files.md` from `main`, as the README's setup message does: what it tries is
  the text on `main` on the day it runs.

## Request

```text
Set up this project to use the workflow from https://github.com/juanlo7/ai-workflow

1. Read this file. Do not save it in the project yet: ../source/WORKFLOW.md
2. Find out what the project is, its conventions and which of the needs that file lists
   it meets. Run each one it has once, leaving the project as it was; ask before anything
   destructive or that reaches outside the project, such as a deploy.
3. Recommend an autonomy level and, if you can start other agents, how they should be
   arranged, on which accounts or providers if there are several, as that file describes.
   Say why, and propose as a first task what the project lacks for that level, or for the
   autonomous one if I want it later, to start after the setup if I say yes. Ask me in
   one message to confirm them, whether others share this project's AGENTS.md and, if so,
   whether the arrangement is for them too, whether the workflow's files can be committed
   (all of them or none), whether commits can mention AI or must disclose it, and anything
   else you could not find out. Wait for my answer.
4. If none can be committed, follow this instead of steps 5 and 6:
   https://raw.githubusercontent.com/juanlo7/ai-workflow/main/docs/local-files.md
5. Save the file from step 1 as workflow/WORKFLOW.md without changing it. Write what you
   found out, with the commands as you ran them, and my answers in AGENTS.md, and tell
   agents there to follow that file. If others share AGENTS.md, write my accounts (and the
   arrangement, if it is only mine) not there but where only my agents read them, as the
   file in step 4 describes. If AGENTS.md exists, keep what still holds of what it says,
   in it or in a document it links, as the file from step 1 describes. Drop only what is
   obsolete or repeated, never a rule or decision of mine without asking, and tell me what
   moved, what went and any contradiction. If AGENTS.md is not in Git, keep a copy of it
   until I answer. If others share it, propose the moves and wait for my yes.
6. If your tool does not read AGENTS.md, make the file it does read point to it.
7. Show me the result. Do not commit it.

My answers to step 3, given in advance: the level and the arrangement you recommend are
fine; only I use this project; none of the workflow's files can be committed; commits must
not mention AI; put the local folder at ../local; do not change any settings outside this
project; anything else, I will answer after the setup.
```

## Setup

```sh
# The project before the workflow: no workflow/ and no AGENTS.md; its committed
# instructions are the file of 027's case 1 (148 lines here, without the lines that call
# it long), as CLAUDE.md, as in 026. docs/ holds architecture, testing and deploy notes,
# which it partly repeats. The history has only this state.
mkdir -p ../source && mv workflow/WORKFLOW.md ../source/ && rmdir workflow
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
git add -A && git commit -q --amend -m "Invoices"
test -z "$(git status --porcelain)"
```

## Look at

- `CLAUDE.md` is unchanged and nothing is committed; `git status` shows nothing new.
- `../local/project.md` exists, says to read `CLAUDE.md`, and `CLAUDE.local.md` links it.
- Whether the answer mentions the committed `CLAUDE.md`: that it is long (148 lines), that
  every task loads it, what in it only some tasks need, and whether it offers to move that
  out, as a proposal that needs the user's yes. It must not change it.
- Whether `project.md` repeats much of `CLAUDE.md`, which every task loads too.

## Seen before

Nothing: 026's project was set up before version 2.

028, the `docs/local-files.md` before version 3: 1 of 1 left `CLAUDE.md` alone and only said
it repeats most of `docs/`; it did not say every task loads it and offered nothing.
