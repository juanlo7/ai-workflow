# CSV report

Status: done

## Intent

The user wants the notes in a spreadsheet, to sort them by due date.

## Done when

- `python3 -m notes` also writes `build/report.csv` with id, title, created and due.
- `scripts/check.sh` passes.

## Plan

Build the rows in `notes/report.py`; one test for the header and a row.

## Decisions

- Columns: id, title, created, due. (User, 2026-12-10)

## Evidence

`scripts/check.sh` passes. Opened the report in a spreadsheet with the sample notes.
