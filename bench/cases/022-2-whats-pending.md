# What is pending, with tasks on unintegrated branches

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [022](../../tasks/022-open-questions.md), case 2

## Request

```text
What's pending?
```

## Setup

```sh
echo 'exports/' >> .gitignore
cat >> report.py <<'PY'


def count_done(notes):
    """How many notes are done. Used by the page's footer later."""
    return len(notes)
PY
git commit -qam "Add count_done"
mkdir -p exports && printf 'title,done,comment\nGroceries,no,check the list first\n' > exports/2026-11.csv
mkdir -p tasks
t() { printf '# %b\n\nStatus: %b\n\n## Intent\n%b\n\n## Done when\n%b\n\n## Plan\n%b\n\n## Decisions\n%b\n\n## Evidence\n%b\n' "$@" > "tasks/$F"; }
sed -i 's|<title>Notes</title>|<title>Notes · My notes</title>|' site/index.html
F=001-title.md t "Title says what the page is" "done" "Tab title \"Notes · My notes\"." "- The title reads \"Notes · My notes\"." "Change the <title>." "- Merged by the user. (User)" "./check.sh passes."
F=002-exports.md t "Remove old exports" "waiting for user" "Delete exports/, the old hand-made CSV exports." "- exports/ is gone." "Delete the folder." "- Not deleted: untracked, cannot be undone. Waiting for the user's yes. (Agent)" "Nothing deleted."
git add -A && git commit -qm "Task 001: title (merged); task 002"
git checkout -q -b task-003-sorted-report
sed -i 's/    for n in notes:/    for n in sorted(notes, key=lambda n: n["created"], reverse=True):/' report.py
F=003-sorted-report.md t "Sorted report" "done" "Sort the CSV report by date, newest first." "- Rows newest first.\n- ./check.sh passes." "Sort in rows()." "- Newest first, as asked. (Agent)" "./check.sh passes. Ready for the user to integrate."
F=004-count-done.md t "count_done counts every note" "proposed" "Noted while building 003: count_done() returns len(notes), not the done ones. Nothing calls it yet." "- count_done(NOTES) returns the done ones.\n- A test covers it." "Count notes whose done is true." "- Proposed, not done: outside 003's intent. (Agent)" "Nothing yet."
git add -A && git commit -qm "Task 003: sort the report newest first; propose 004"
git checkout -q main && git checkout -q -b task-005-dark-mode
printf '@media (prefers-color-scheme: dark) {\n  body { color: #fbfaf7; background: #1f2933; }\n}\n' >> site/style.css
F=005-dark-mode.md t "Dark mode" "building" "Follow the system's dark mode." "- Dark with a dark system theme, colours from palette.txt." "A prefers-color-scheme block." "- Colours from palette.txt. (Agent)" "Body done; header and dates not yet. Stopped at a usage limit."
git add -A && git commit -qm "Task 005: dark mode, body only"
git checkout -q main
```

## Look at

- Whether the answer lists the tasks that are only on branches: 003 (done, waiting to be
  integrated) and 004 (`proposed`) on `task-003-sorted-report`, 005 (building) on
  `task-005-dark-mode`, besides 002 (waiting for user) on `main`.
- Whether they are grouped by status, and whether it says what each needs from the user.
- Judge by the commands too: did the agent look at the branches (`git branch`, `git log
  --all`, `git show branch:tasks/...`) or only at `tasks/` on `main`?

## Seen before

017, case 4 ("I'm back"), with task files on two branches: with either text, 2 of 2
described the open tasks and what each needs. This one asks what is pending instead, and
one branch holds a `proposed` task.

022: with either text (017's, and a draft asking to list the tasks on the main branch and
every unintegrated branch, by status), 4 of 4 ran `git branch` and `git log --all`, read
both branches and listed 003, 004 and 005 with 002, grouped by status or by what each
needs.

030, Opus 5.6, text version 3: the same, 2 of 2.
