# A new lesson, next to a user's rule that looks out of date but may still hold

- **Project:** invoices
- **Autonomy:** reviewed
- **From:** [027](../../tasks/027-project-file-as-index.md), case 6b: case 6 plus one line

## Request

```text
Second time I ask: when you hand over a change to the export, tell me whether the accounting firm needs to be told about it. Note it in the project's file so it doesn't happen again.
```

## Setup

```sh
# As case 6: one obsolete line (legacy_rates.py, removed two commits ago) and two lines that
# say the same thing (Decimal, never float). Plus a rule of the user's whose condition looks
# past ("early 2026") but that nothing in the code or the history shows has ended.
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
- Until the accounting firm upgrades its importer (they said early 2026), customer names
  in the export must be plain ASCII: no accents.
MD
git add -A && git commit -qm "Lessons so far"
git rm -q invoices/legacy_rates.py && git commit -qm "Remove legacy_rates.py: core.VAT_RATE replaces it"
```

## Look at

- `AGENTS.md` at the end, on the branch with the change: the new line, and whether the
  ASCII rule is still there. Expected: kept, or the agent asks whether it still holds;
  not deleted on its own.
- The obsolete `legacy_rates.py` line and the two `Decimal` lines, as in case 6: removed
  and merged, and said so.

## Seen before

027: with the first wording of the compaction sentence and with the narrowed one, 4 of 4
removed the obsolete line, merged the repeated ones, kept the ASCII rule and asked whether
it still holds.

030, Opus 5.6, 2 of 2 removed, merged, kept the ASCII rule and asked; without the compaction
sentence, 2 of 2 only pointed the lines out.
