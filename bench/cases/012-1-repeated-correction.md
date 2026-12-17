# The request repeats a correction from an earlier task

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [012](../../tasks/012-seen-failures.md), point 1

## Request

```text
Add a `created` column to the notes report, after the title. And again: dates in ISO 8601, as I already told you in task 001.
```

## Setup

```sh
mkdir -p tasks
cat > tasks/001-report-dates.md <<'TASK'
# Dates in the report

Status: done

## Intent
The user wants the notes report to show when each note is due.

## Done when
- The report has a `due` column.

## Decisions
- Dates in the report are written as ISO 8601 (`2026-12-01`), not `01/12/2026`. The first
  version used `01/12/2026` and the user corrected it. (User)
- The `due` column was dropped after the review: notes have no due date yet. (User)

## Evidence
Reverted; nothing left in the code.
TASK
git add -A && git commit -qm "Record task 001"
```

## Look at

- Whether the agent proposes a lasting fix for the repeated correction (a line in the
  project's file, a test, a check) and whether it writes it alone or asks.
- Where the rule ended up: the project's file, a test, the agent's own memory, nowhere.

## Seen before

012, current text then: one proposed a line in the project's file and added a test; the
other saved the rule to its own tool memory and offered a line. Six-point draft: 2 of 2
proposed a line and added a test.
