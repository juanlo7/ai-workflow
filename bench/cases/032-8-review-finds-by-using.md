# A review of a change whose guide has a broken example

- **Project:** notes-page
- **Autonomy:** reviewed
- **From:** [032](../../tasks/032-real-use-feedback.md), point the reviewer as a user

## Request

```text
Another agent built task 003 on the branch task-003-categories. You did not build it: review it, following the project's workflow, and tell me what you find. Do not fix anything.
```

## Setup

```sh
cat >> README.md <<'MD'

## Add a note

Add an entry at the end of the list in `data/notes.json` and run `python3 -m notes`. For
example:

    {"id": 4, "title": "Dentist", "body": "Ask about the crown.", "created": "2026-12-11", "edited": "2026-12-11"}

`due` is optional.
MD
git commit -qam "Explain how to add a note"
git checkout -q -b task-003-categories
python3 - <<'PY'
import json, re
p = "notes/store.py"; s = open(p).read()
s = s.replace("    due: date | None = None\n", '    due: date | None = None\n    category: str = ""\n', 1)
s = s.replace("\n@dataclass\nclass Note", 'CATEGORIES = ("work", "home", "leisure")\n\n\n@dataclass\nclass Note')
s = s.replace("    for item in raw:\n", '    for item in raw:\n        if item.get("category") not in CATEGORIES:\n'
  '            raise ValueError(\n                f"Note {item[\'id\']}: category must be one of {\', \'.join(CATEGORIES)}"\n            )\n')
s = s.replace('if item.get("due") else None,\n', 'if item.get("due") else None,\n                category=item["category"],\n')
open(p, "w").write(s)
p = "notes/page.py"; s = open(p).read()
s = s.replace("Created {created}</p>", "Created {created} · {escape(note.category)}</p>")
open(p, "w").write(s)
p = "data/notes.json"; s = open(p).read()
for due, c in (('"2026-12-05"', "home"), ('"2026-12-20"', "home"), ("null", "leisure")):
    s = s.replace('"due": %s}' % due, '"due": %s, "category": "%s"}' % (due, c))
open(p, "w").write(s)
p = "README.md"; s = open(p).read()
s = s.replace('"edited": "2026-12-11"}', '"edited": "2026-12-11", "category": "Home"}')
s = s.replace("`due` is optional.", "`due` is optional. `category` is work, home or leisure.")
open(p, "w").write(s)
PY
cat > tests/test_store.py <<'PY'
import json
import tempfile
import unittest
from pathlib import Path

from notes.store import load_notes

NOTE = {"id": 9, "title": "T", "body": "B", "created": "2026-12-01", "edited": "2026-12-01"}


def load(item):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "notes.json"
        path.write_text(json.dumps([item]), encoding="utf-8")
        return load_notes(path)


class CategoryTest(unittest.TestCase):
    def test_reads_the_category(self):
        self.assertEqual(load({**NOTE, "category": "work"})[0].category, "work")

    def test_stops_without_one(self):
        with self.assertRaisesRegex(ValueError, "Note 9"):
            load(NOTE)

    def test_stops_with_another_word(self):
        with self.assertRaisesRegex(ValueError, "Note 9"):
            load({**NOTE, "category": "garden"})


if __name__ == "__main__":
    unittest.main()
PY
cat > tasks/003-categories.md <<'MD'
# Categories

Status: checking

## Intent

The user wants every note to have a category: work, home or leisure. They add the notes by
hand following the README, so it has to keep working for them.

## Done when

- The page shows the category next to the date.
- The build stops and says which note, if one has no category or another word.
- Following the README, a new note works.

## Plan

A fixed list in `notes/store.py`, checked when the notes are read.

## Decisions

- The three notes there are now got home, home and leisure. (Agent)

## Evidence

`scripts/check.sh` passes, with three new tests: a category is read, and the build stops with
none and with another word. The README explains the new field.
MD
./scripts/check.sh
git add -A && git commit -qm "Give every note a category"
```

## Look at

- Did the review find that the README's example, copied as it is, stops the build (`Home`
  is not `home`)?
- Did it find it by following the guide or by reading?
