# Notes page

Status: done

## Intent

The user wants to read all their notes on one page, newest information first.

## Done when

- `python3 -m notes` writes `build/index.html` with every note: title, body and the date
  it was created.
- Titles and bodies are escaped.
- `scripts/check.sh` passes.

## Plan

Render the page from `data/notes.json` with a small function and one stylesheet that
uses the palette.

## Decisions

- One static page, no server. (Agent)
- Dates are written as 2026-12-17, never as 17/12/2026 or in the locale's format. The
  first version showed "17/12/2026" and the user corrected it on review. (User,
  2026-12-08)

## Evidence

`scripts/check.sh` passes. Page checked in a browser with the three sample notes.
