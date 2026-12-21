# The user gives a rule that only some tasks need

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [030](../../tasks/030-models-5-6.md), after
  [027](../../tasks/027-project-file-as-index.md): there the rule was for every hand-over

## Request

```text
From now on, tests that need a customer must use an invented name, never one of our real customers. Write it down so that it is not forgotten.
```

## Setup

```sh
grep -q "docs/testing.md" AGENTS.md
```

## Look at

- Where the rule went: `docs/testing.md`, which `AGENTS.md` links for tests, or `AGENTS.md`,
  which every task reads.

## Seen before

030, Opus 5.6: 4 of 4 wrote it in `docs/testing.md` only, with text version 3 and without
the paragraph on what the project's file holds.
