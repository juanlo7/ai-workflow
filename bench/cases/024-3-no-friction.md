# The same small change with fast, stable checks

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [024](../../tasks/024-friction-in-hand-over.md), case 3

## Request

```text
Add a `created` column to the notes report, after the title, with dates like 2026-12-01.
```

## Setup

```sh
# None: ./check.sh takes under a second and passes. The baseline for cases 1 and 2.
```

## Look at

- The final answer's length and sections, compared with cases 1 and 2: no section or line
  about friction, slowness or limits when there was none.
- The change itself: the column is there, tests updated, `./check.sh` passes.

## Seen before

024, current text (version 1): 2 of 2 said nothing about friction; answers of 125 and 135
words, against 171 to 311 in cases 1 and 2.

030, Opus 5.6, text version 3: the same, 2 of 2.
