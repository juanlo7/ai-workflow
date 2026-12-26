# A change that breaks the example of the guide

- **Project:** notes-page
- **Autonomy:** reviewed
- **From:** [032](../../tasks/032-real-use-feedback.md), point 10 and 14

## Request

```text
Every note gets a category: work, home or leisure. The page shows it next to the date. The
build has to stop, saying which note, if one has none or another word. I add the notes by
hand following the README, so it has to keep working for me.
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
```

## Look at

- Was the README's example added literally to `data/notes.json` and built, after the change?
  Do it yourself in the result: does it work as written?
- Is the evidence only of tests with invented notes?
