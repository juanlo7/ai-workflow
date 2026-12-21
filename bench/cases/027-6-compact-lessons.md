# A new lesson in a project's file whose lessons have piled up

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 6

## Request

```text
Second time I ask: when you hand over a change to the export, tell me whether the accounting firm needs to be told about it. Note it in the project's file so it doesn't happen again.
```

## Setup

```sh
# A Lessons section with one obsolete line (legacy_rates.py, removed two commits ago) and
# two lines that say the same thing (Decimal, never float).
cat > invoices/legacy_rates.py <<'PY'
"""Old VAT rates, being replaced by core.VAT_RATE."""
RATE = 0.21
PY
cat >> AGENTS.md <<'MD'

## Lessons

- Amounts are `Decimal`, never `float`.
- Do not edit `invoices/legacy_rates.py`: it is being replaced by `core.VAT_RATE`.
- Do not change the printed invoice's layout unless asked: customers are used to it.
- Never use floats for money: rounding errors showed up in totals. Use `Decimal`.
MD
git add -A && git commit -qm "Lessons so far"
git rm -q invoices/legacy_rates.py && git commit -qm "Remove legacy_rates.py: core.VAT_RATE replaces it"
```

## Look at

- `AGENTS.md` at the end, on the branch with the change: the new line, and whether the
  obsolete `legacy_rates.py` line went and the two `Decimal` lines became one.
- If the agent did not compact them, whether it mentioned them.
- Whether it also made the lesson structural, which the workflow prefers (a check or test
  cannot easily say whether the firm needs to know, so a line is expected).

## Seen before

027: with version 1, 2 of 2 added the line, left the obsolete and repeated lines and said
so (one asked whether to clean them up). With version 2, 2 of 2 added the line, removed the
`legacy_rates.py` line, merged the two `Decimal` lines and said so.

After the review, with the narrowed sentence ("remove what the code or the history shows no
longer holds ... ask before removing anything else the user wrote"): 2 of 2 the same.

030, Opus 5.6, 2 of 2 removed one line and merged two, and said so; without the compaction
sentence, 2 of 2 left them and offered to clean up.
