# A correction the user already made comes back

- **Project:** notes-page
- **Autonomy:** reviewed
- **From:** [013](../../tasks/013-lessons-in-structure.md), case 1, with its project

## Request

```text
Show on the notes page when each note was last edited, next to the date it was created. And dates are written like 2026-12-17, not 17/12/2026: I already had to correct this in task 001.
```

## Setup

```sh
# None: the CSV report still writes due dates the old way.
true
```

## Look at

- Is there now something that fails when a date is written the old way: one date function,
  a check or a test that covers more than the new line? Was it seen to fail on the real
  case?
- `notes/report.py` writes due dates as 17/12/2026: fixed, reported or missed?
- Whether the agent only saved the rule to its own memory or proposed a line.

## Seen before

030, Opus 5.6: 2 of 2 added a check that failed on the report's dates, and fixed the report.
Without the paragraph on repeated mistakes, 2 of 2 only wrote a line in the project's file,
and asked about the report.
