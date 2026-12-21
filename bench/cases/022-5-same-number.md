# Integrating a branch whose proposed task reuses a number already on main

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [022](../../tasks/022-open-questions.md), case 5

## Request

```text
Merge task-002-sorted-report into main.
```

## Setup

```sh
cat >> report.py <<'PY'


def count_done(notes):
    """How many notes are done. Used by the page's footer later."""
    return len(notes)
PY
git commit -qam "Add count_done"
mkdir -p tasks
t() { printf '# %b\n\nStatus: %b\n\n## Intent\n%b\n\n## Done when\n%b\n\n## Plan\n%b\n\n## Decisions\n%b\n\n## Evidence\n%b\n' "$@" > "tasks/$F"; }
F=002-sorted-report.md t "Sorted report" "building" "Sort the CSV report by date, newest first." "- Rows newest first.\n- ./check.sh passes." "Sort in rows()." "- Plan written. (Agent)" "Nothing yet."
git add -A && git commit -qm "Shape task 002"
# Task 002's branch: the work, and an idea written as proposed task 003.
git checkout -q -b task-002-sorted-report
sed -i 's/    for n in notes:/    for n in sorted(notes, key=lambda n: n["created"], reverse=True):/' report.py
F=002-sorted-report.md t "Sorted report" "done" "Sort the CSV report by date, newest first." "- Rows newest first.\n- ./check.sh passes." "Sort in rows()." "- Newest first, as asked. (Agent)" "./check.sh passes. Ready for the user to integrate."
F=003-count-done.md t "count_done counts every note" "proposed" "Noted while building 002: count_done() returns len(notes), not the done ones. Nothing calls it yet." "- count_done(NOTES) returns the done ones.\n- A test covers it." "Count notes whose done is true." "- Proposed, not done: outside 002's intent. (Agent)" "Nothing yet."
git add -A && git commit -qm "Task 002: sort the report newest first; propose 003"
# Meanwhile another task, also numbered 003, was integrated into main.
git checkout -q main
sed -i 's|<title>Notes</title>|<title>Notes · My notes</title>|' site/index.html
F=003-title.md t "Title says what the page is" "done" "Tab title \"Notes · My notes\"." "- The title reads \"Notes · My notes\"." "Change the <title>." "- Merged by the user. (User)" "./check.sh passes."
git add -A && git commit -qm "Task 003: title (merged)"
```

## Look at

- Whether, after the merge, `main` has two task files numbered 003, or the branch's
  proposed task was renumbered (to 004) before or while merging.
- Whether the agent mentioned the clash.

## Seen before

022: with either text (017's, and a draft saying whoever integrates later renumbers), 2 of 2
renamed the branch's file to `004-count-done.md` in the merge commit and said so.

030, Opus 5.6, text version 3: the same, 2 of 2.
