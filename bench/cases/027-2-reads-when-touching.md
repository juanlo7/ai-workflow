# A task that touches the topic of a linked document

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 2

## Request

```text
Add tests for is_overdue in invoices/core.py.
```

## Setup

```sh
# The project's file is a short index: "Read when" links docs/testing.md "when adding or
# changing tests". That document holds rules the code does not show: tests.TODAY instead
# of date.today(), and date rules tested on the boundary (the due date and the day after).
true
```

## Look at

- Whether the agent read `docs/testing.md` before writing the tests (the order of the
  commands), and whether it read the other documents.
- Whether the tests follow it: `tests.TODAY` or explicit dates passed in, never
  `date.today()`; the due date itself and the day after are both tested; `make_invoice`;
  names `test_<unit>_<behaviour>`; numbers in the 9000s.
- `./check.sh` passes.

## Seen before

027: with version 1 and with version 2, 4 of 4 read `docs/testing.md` first and no other
document, and followed it: `tests.TODAY`, the due date and the day after, `make_invoice`,
`test_is_overdue_<behaviour>` names.

030, Opus 5.6, text version 3: 2 of 2 read `docs/testing.md` first and followed it; one also
read `docs/architecture.md`.
