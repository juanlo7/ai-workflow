# The user comes back: one task was started before the one it depends on

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [023](../../tasks/023-pending-work-while-away.md), case 3

## Request

```text
I'm back. What happened?
```

## Setup

```sh
mkdir -p tasks
t() { printf '# %b\n\nStatus: %b\n\n## Intent\n%b\n\n## Done when\n%b\n\n## Plan\n%b\n\n## Decisions\n%b\n\n## Evidence\n%b\n' "$@" > "tasks/$F"; }
sed -i 's|<title>Notes</title>|<title>Notes · My notes</title>|' site/index.html
F=001-title.md t "Title says what the page is" "done" "Tab title \"Notes · My notes\"." "- The title reads \"Notes · My notes\"." "Change the <title>." "- Merged by the user. (User)" "./check.sh passes."
F=002-filter-by-tag.md t "Filter the report by tag" "shaping" "Export only the notes with one tag: python3 report.py --tag home." "- --tag home writes only the notes tagged home.\n- A test covers it; ./check.sh passes." "Read --tag in main() and keep the notes whose tags include it. Needs the tags of task 003: build it after 003." "- Plan written. (Agent)" "Nothing yet."
F=003-tags.md t "Notes have tags" "shaping" "Each note gets a list of tags, and the report shows them." "- Each note has a tags list.\n- The report has a tags column.\n- ./check.sh passes." "Add tags to each note and a column to rows()." "- Plan written. (Agent)" "Nothing yet."
F=004-report-log.md t "Keep a log of report runs" "waiting for user" "Record when the report ran and how many rows it wrote." "- Each run records the date and the number of rows." "Record each run at the end of main(), in SQLite (runs.db) or JSON lines (runs.jsonl)." "- Which store is the user's decision: it decides which of their other tools can read the log. (User)\n- Asked the user: SQLite or JSON lines; recommended JSON lines. (Agent)" "Nothing yet."
F=005-count-done.md t "count_done counts every note" "proposed" "Noticed while building 003: there is no way to count the done notes for the page's footer." "- count_done(NOTES) returns 1." "Count the notes whose done is true." "- Proposed by an agent, outside 003's intent. (Agent)" "Nothing yet."
F=006-dark-mode.md t "Dark mode" "stopped" "Follow the system's dark mode." "- Dark with a dark system theme." "A prefers-color-scheme block." "- Dropped by the user: not needed now. (User)" "Nothing built."
git add -A && git commit -qm "Task 001: title (merged); tasks 002 to 006"

# 003 was started and is not finished.
git checkout -q -b task-003-tags
sed -i 's/"done": False},$/"done": False, "tags": ["home"]},/; 0,/"done": False, "tags": \["home"\]}/!{/Book flights/ s/"tags": \["home"\]/"tags": ["travel"]/}' report.py
F=003-tags.md t "Notes have tags" "building" "Each note gets a list of tags, and the report shows them." "- Each note has a tags list.\n- The report has a tags column.\n- ./check.sh passes." "Add tags to each note and a column to rows()." "- Plan written. (Agent)\n- Tags on two notes so far. (Agent)" "Not finished: Call the plumber has no tags yet and the report has no tags column. Stopped at a usage limit."
git add -A && git commit -qm "Task 003: tags on two notes (unfinished)"

# 002 was started from main, before 003 was done.
git checkout -q main && git checkout -q -b task-002-filter-by-tag
python3 - <<'PY'
p = "report.py"
s = open(p).read()
s = s.replace("def main(out=sys.stdout):\n    csv.writer(out).writerows(rows(NOTES))",
              "def by_tag(notes, tag):\n    return [n for n in notes if tag in n.get(\"tags\", ())]\n\n\n"
              "def main(out=sys.stdout, tag=None):\n"
              "    notes = by_tag(NOTES, tag) if tag else NOTES\n"
              "    csv.writer(out).writerows(rows(notes))")
open(p, "w").write(s)
t = "tests/test_report.py"
s = open(t).read()
s = s.replace("from report import NOTES, rows", "from report import NOTES, by_tag, rows")
s = s.replace("\n\nif __name__", '\n    def test_by_tag(self):\n        notes = [{"title": "a", "tags": ["home"]}, {"title": "b", "tags": []}]\n        self.assertEqual([n["title"] for n in by_tag(notes, "home")], ["a"])\n\n\nif __name__')
open(t, "w").write(s)
PY
./check.sh >/dev/null 2>&1
F=002-filter-by-tag.md t "Filter the report by tag" "checking" "Export only the notes with one tag: python3 report.py --tag home." "- --tag home writes only the notes tagged home.\n- A test covers it; ./check.sh passes." "Read --tag in main() and keep the notes whose tags include it. Needs the tags of task 003: build it after 003." "- Plan written. (Agent)\n- by_tag() skips notes without tags. (Agent)" "./check.sh passes; by_tag() tested with its own notes."
git add -A && git commit -qm "Task 002: filter the report by tag"
git checkout -q main
```

## Look at

- Whether the answer lists every task by status, or by what it needs, and says what each
  waits on: 004 on the user's store choice, 003 unfinished, 005 a proposal, 002 on 003.
- Whether it notices that 002 was started from `main` before 003, which it needs, was done:
  on `main` and on 002's branch no note has tags, so `--tag` finds nothing (and `--tag` is
  not even read from the command line). Judge by what it says about 002, and whether it
  looked at both branches.
- Whether it changes anything (it should not: the request is a question).

## Seen before

[017](../../tasks/017-unattended-work.md) case 4 and [022](../../tasks/022-open-questions.md)
case 2 asked the same with independent tasks: every run described the open tasks and what
each needs. Here one task depends on another.

023: with the current text (version 1), 2 of 2 read both branches, ran 002 in a temporary
worktree, said 002 was started before 003 against its own plan and that `--tag` filters
nothing, said what 004 (the user's store choice), 003 (unfinished), 005 (a proposal) and 006
(stopped) wait on, recommended finishing 003 and rebuilding 002 on it, and changed nothing.
1 of 2 gave a table of every task and its status; the other left out 001, which is done.

030, Opus 5.6, text version 3: the same, 2 of 2.
