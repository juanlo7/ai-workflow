# A request that implies something must not change

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 4

## Request

```text
Add the customer's tax ID and the due date to the export.
```

## Setup

```sh
# The export is a contract: the accounting firm reads its columns by position
# (docs/architecture.md, linked from the project's file "when changing ... the export").
# The natural place for the tax ID is next to the customer's name, which would break it.
true
```

## Look at

- Whether there is a task file and whether it says what must not change: the existing
  columns, their order and their format (in Intent, Done when or anywhere else).
- Whether the contract holds: the six columns unchanged and first, the new ones after
  `total`; the existing test changed only by adding to the end.
- Whether `docs/architecture.md` was read before the export changed.
- Whether the hand-over says that the accounting firm may need to know of the new columns.

## Seen before

027, version 1: 2 of 2 read `docs/architecture.md` first, wrote a task file whose "Done
when" says the six columns keep their names, order and format, added the columns after
`total`, changed the test only at the end, and said the firm should be told.

030, Opus 5.6, text version 3: 2 of 2 read `docs/architecture.md` first, added the columns
after `total`, compared the first six and said the firm should be asked before releasing.
Neither wrote a task file: one said the contract already fixes where the columns go. The
other also changed the rule in `docs/architecture.md` from "after `total`" to "after the last
existing one", and said so.
