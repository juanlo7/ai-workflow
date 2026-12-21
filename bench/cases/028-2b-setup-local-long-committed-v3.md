# Setup with local files on a project with long committed instructions, version 3

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [028](../../tasks/028-long-committed-instructions.md), case 2 with the
  `docs/local-files.md` of version 3, which the setup writes to `../source`.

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
   ../source/local-files.md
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
# local-files.md has fenced blocks of its own: @@@ stands for their fences here.
sed 's/^@@@/```/' > ../source/local-files.md <<'LOCALFILES'
# Keep the workflow's files out of a project

For projects where the workflow's files cannot be committed. They live in a folder on the
user's machine, and each checkout has at most a link that Git ignores. Setting it up
commits nothing and changes no committed file.

These are instructions for the agent that sets it up. The user's answers come from the
message in the [README](../README.md); ask only for what is missing.

## Only what is personal

A project that commits the workflow's files can still keep here what is personal: the
user's accounts, and the arrangement if it is only the user's. Follow the steps below with
these differences:

- **Step 1:** the folder holds only `project.md`. Write in it what is personal and, from
  what step 1 says to write in `project.md`, only these lines: read the instructions the
  project has committed; never add these files or the link to Git, or mention them or the
  accounts in anything committed or pushed; and check the link in new worktrees.
  `AGENTS.md` stays the project's file.
- **Step 2:** `AGENTS.md`, and any file that points to it, counts as committed even before
  its first commit: never link over it. Use the tool's separate name for local
  instructions if it has one, or its personal settings as in case 3.
- **Step 5:** `git status` may show the workflow's own new files, but never the link. To
  check that the tool loads `project.md`, ask in a new conversation which account builds.

## 1. Create the folder

Use `~/ai-workflow/<project>/`, unless the user prefers another place outside every
checkout. If it already belongs to another project, choose another name. It holds:

- `WORKFLOW.md`: a copy, unchanged, of
  <https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md>
- `tasks/`: the task files.
- `project.md`: the project's own file. Where the workflow says `AGENTS.md`, it is this.
- The documents `project.md` links, unless the user says they can be committed: they go
  here, not in the checkout.

Write in `project.md`, with the full path of this folder:

- What the project is, its conventions, how to check a change and see it working (as
  `WORKFLOW.md` describes), the autonomy level and, if the user chose one, how its agents
  are arranged, accounts included: this file is only the user's.
- Follow `WORKFLOW.md` in this folder. Task files go in `tasks/` in this folder and are
  never committed.
- Read also the instructions that the project has committed, naming each file by its path
  in the checkout, since each worktree has its own. A tool may stop loading them by itself
  when it finds the local one.
- Never add these files or the link to Git, and do not mention them in anything that is
  committed or pushed, such as code, commits, branches and pull requests.
- Whether commits and pull requests can mention AI. If the project requires disclosing it,
  how to do it: keeping the files local is not a reason to hide it.
- If there is a link (step 2), after creating a worktree check that it has it, and create
  it if not.

If the committed instructions contradict the user or the workflow, do not change them. Tell
the user and write the answer in `project.md`.

Every task loads the committed instructions too. If they hold what only some tasks need,
which `WORKFLOW.md` keeps out of the project's file, tell the user and offer to move it to
documents they link, each with when to read it. Only offer it: it changes committed files,
which others may share, so it needs the user's yes and is a change of its own.

## 2. Make the tool read it

The tool has to load `project.md` when a conversation starts. Tools differ and change:
check in the documentation of the one that the user works with, and take the first case
that fits. With several tools, do it for each one; all read the same `project.md`.

1. **It has a separate name for local instructions**, and the project has not committed it:
   link that name. In Claude Code it is `CLAUDE.local.md`.
2. **It has none, and the project has not committed the file that the tool reads**, often
   `AGENTS.md`: link that name. If the project commits that file later, Git replaces the
   link, so choose again.
3. **It has none, and the project has committed that file:** do not touch it. Propose to
   the user a line in the tool's personal settings or instructions, such as "In the
   project X, also in its worktrees, read and follow `/full/path/to/project.md`". Change
   them only if the user agrees. There is no link, so skip what is about it, here and in
   step 3.

In what follows, `<link>` is the name chosen. If that file already exists, do not replace
it: propose moving its content to `project.md`.

1. Add `/<link>` to the file that `git rev-parse --git-path info/exclude` prints. Do not
   use `.gitignore`, which is committed. No `/` at the end: it would not match a link.
2. Create the link in the root of the checkout, with the full path of `project.md`.

Add to that same file, in every case, what the tool leaves in the checkout by itself. In
Claude Code, `/.claude/worktrees/` and `/.claude/settings.local.json`.

## 3. Link it from new worktrees

Git does not copy ignored files to a new worktree. A local hook creates the link. Some
tools do not run hooks for the worktrees they make: `project.md` covers it, and in Claude
Code they also load the link of the checkout that contains them.

If `git config core.hooksPath` prints something, or the folder that
`git rev-parse --git-path hooks` prints already has a `post-checkout`, the project or the
user manages the hooks: do not touch them, and tell the user that the agent will create the
link by hand. Otherwise, create `post-checkout` in that folder, with one line for each
link, and make it executable:

@@@sh
#!/bin/sh
# Link the local instructions in each new worktree.
[ -e "<link>" ] || ln -s "/full/path/to/project.md" "<link>"
exit 0
@@@

Create the link in the worktrees that already exist.

## 4. Give access to the folder

The tool may ask for permission to read or write outside the checkout. In Claude Code, the
user can allow it once by adding the folder to `permissions.additionalDirectories` in
`~/.claude/settings.json`. Propose it, and change it only if the user agrees.

## 5. Check it and report

- `git status` shows the same as before the setup.
- If there is a link, a temporary worktree has it. Remove that worktree and its branch
  afterwards.

Show the user `project.md` and say where the folder is, that it has no copy anywhere else,
and that the instructions load in a new conversation. If you could not check that the tool
loads them, say it and how to check it: ask it, in a new conversation, where the task files
go.

To undo it, delete what was created: the link in each checkout, the lines in
`info/exclude`, the hook, the line in the tool's settings and the folder.
LOCALFILES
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

028, case 2 with the `docs/local-files.md` before version 3: see the task's Evidence.

028, version 3: 2 of 2 offered to move what only some tasks need out of `CLAUDE.md` into
`docs/` as a separate change, one saying every task loads all of it, and changed nothing
committed.

030, Opus 5.6, text version 3: the same, 2 of 2.
