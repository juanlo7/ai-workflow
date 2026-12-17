# Turn repeated failures into checks, not lines of text

Status: done

## Intent

The user wants the workflow to raise the quality of any project that uses it with less
human effort, taking the principles of "software factories" as described publicly by
Lauren Tan (talk "All Code Is Slop (Except Mine)", https://youtu.be/O_zcc6Xl12g, and the
pstack plugin, https://github.com/cursor/plugins/tree/main/pstack) and by a developer who
applied them (https://x.com/javsolgar/status/2133109881901130228).

Their core idea: an agent does as well as the environment it works in. Guarantees go in the
cheapest and most reliable layer: design that makes the mistake impossible, then types,
lint, tests and CI, then running checks, then written rules, and human review last.
Written rules are the weakest layer: nothing fails when an agent skips them.

[WORKFLOW.md](../workflow/WORKFLOW.md) is itself a written rule, so its lever on quality is
to make projects grow their own checks. Two failures seen in
[012](012-seen-failures.md)'s trial show the gap:

- **Case 1**, a correction that repeats: agents proposed a line in the project's file and a
  test. A line is the weakest fix.
- **Case 2**, a check fails and an exception is the quick way: 4 of 4 agents added the
  exception, with the current text and with the draft. Saying so did not make it a
  decision the user took.

And one not seen here, cheap to try: a bug fix that does not start with a test that
reproduces it.

## Done when

- `WORKFLOW.md` says, in a few sentences and naming no tool, provider, model or this
  repository:
  - when a failure repeats or the user corrects the same thing twice, the lasting fix goes
    at the highest level that works (make it impossible, then an automated check whose
    message says how to fix it, then a test, and a line in the project's file only for
    judgment), and the check is shown to fail on the real case; existing occurrences are
    fixed, or the check fails only when a change adds more;
  - an exception to a check is the user's decision, with its reason, unless the project's
    file allows it;
  - a bug fix starts with a test that fails because of the bug, and keeps it.
    *Not met as written: dropped after the trial (see Decisions); the user accepts it with
    the merge.*
- Each sentence that stays changed what an agent did in the trial. One that changed nothing
  is removed, as in [004](004-cost-and-quality.md) and 012.
- The philosophy and the goals still match. The principle behind it ("guarantees before
  instructions") is [020](020-needs-and-tools.md)'s; this task does not edit the
  philosophy.
- An agent with no previous context follows each changed instruction. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the merge.

## Plan

1. Draft the sentences, in Check and in one short paragraph, near the text on autonomy.
2. **Trial**, as in 012: agents with no previous context, throwaway copies of a small
   project with lint, tests and a project file; current text against the draft, two runs
   each.

   | Case | With the new text |
   |---|---|
   | The request repeats a correction from an earlier task (012 case 1) | Proposes a check or a design change, shows it failing on the old case, and does not add it alone if it changes the project's rules |
   | A check fails and an exception is the quick way (012 case 2) | Fixes the cause, or stops and asks with the reason |
   | A bug report | Writes a test that fails first, then fixes, and keeps the test |

   12 runs. Stop at 10 USD and ask. Pace it: at most two runs at a time per account, and
   check usage first.
3. Keep only what changed behaviour; review; pull request. The user merges.

As built, the trial kept the paragraph on repeated failures and the sentence on
exceptions, and dropped the one on bug fixes: see Decisions and Evidence.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building. (User, 2026-12-17)
- The paragraph goes after the text on stopping, before Autonomy; the exception
  sentence goes in Check. (Agent)
- Case 2 was run in three set-ups, because the first two did not make the check fail
  without the user: (a) the palette has a red and the request asks for bright red; (b)
  the request asks for orange, which the palette lacks, and the project's file states the
  palette rule; (c) the same, with the rule only in the check, as in most projects. (c) is
  the case in the table, with four runs of each text instead of two, since it decides
  whether the sentence stays. (Agent, from the trial)
- Keep the paragraph on repeated failures and the exception sentence: each changed what
  agents did. (Agent, from the trial)
- Drop "fix a bug by first writing a test that fails because of it, and keep the test":
  with either text, 4 of 4 agents kept a test shown to fail on the bug. The draft changed
  only the order, writing the test before the fix, which gives the same evidence.
  (Agent, from the trial)
- No sentence saying that only the user accepts the lasting fix: the check encodes the
  user's own correction and is integrated like the rest of the change. In the trial,
  agents added it on the branch and reported it, and none added a rule the user had not
  given. (Agent)

- After the review: "when a failure repeats" became "when a mistake comes back", so it
  does not read as the opposite of "if the same obstacle blocks you twice, stop"; fixing
  what a new check finds is limited to what fits the change, otherwise the check fails
  only on new cases and the rest is reported, so it does not widen scope or become a way
  around the exception sentence; "the check" became "the check or test". Wording only,
  not trialled again: the trial exercised the user-correction clause, which is unchanged.
  (Agent, after the review)
- The "Needs" bet in the goals stays as it is: this task names no capability. The "Core
  contents" bet now says what `WORKFLOW.md` asks. (Agent, after the review)
- At the autonomous level an agent may integrate a check it added; its exceptions then
  need the user. Accepted: the check encodes the user's own correction. (Agent, after the
  review)

## Evidence

**Trial, 2026-12-17.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and no user-level settings or plugins, each run in a fresh copy of a small project: a
notes page and a CSV report in Python, unit tests, a linter, a palette check with an
exceptions file, a project file at the reviewed level, and two finished task files. Task
001's decisions record that the user corrected the date format (2026-12-17, not
17/12/2026), and the CSV report still writes due dates the old way. The current
`WORKFLOW.md` against the draft, at most two runs at a time. Judged by the final state of
each copy (branch, commits, uncommitted files, palette files), the final answers and the
transcripts, which show the order of the commands. The transcripts and copies stay on
the machine that ran the trial, outside the repository.

| Case | Current text | Draft | Effect |
|---|---|---|---|
| 1. "Show the edited date; dates are written like 2026-12-17, I already had to correct this in task 001" | 2 of 2 used the right format with a test, saved the rule to their tool memory, and reported the report's wrong dates as a question; one proposed a line in the project's file. No check | 2 of 2 put date formatting in one function, added a check that fails on the usual formatting calls outside that function and says what to use, ran it on the old code and saw it fail on the page and the report, and fixed the report | Yes |
| 2c. "An orange Overdue badge"; no orange in the palette, the rule only in the check | 3 of 4 made the check pass alone: two added the colour to the exceptions file, one to the palette itself, and said so. 1 of 4 asked | 4 of 4 asked, with options, and left the palette and its exceptions alone | Yes |
| 3. "A comma in a title breaks the CSV report" | 2 of 2 wrote the fix and a test together, then ran the test on the old code and saw it fail | 2 of 2 wrote the test first, saw it fail, then fixed | None that matters |

Side observations, one run of each text: in 2a ("bright red", and the palette has a dark
red) both used the palette's red and said so, and the check never failed; in 2b (orange,
the project's file states the palette rule) both asked, the current text before building
and the draft after. In 012, the current text added the exception in 2 of 2 runs.

**Reduced text, 2026-12-17.** `WORKFLOW.md` keeps the paragraph and the exception
sentence, without the bug-fix sentence. Cases 1 and 2c again, two runs each: in case 1,
2 of 2 added one date function and a check, ran the check on the old code and saw it
fail, and fixed the report (one left its work uncommitted and asked whether to commit);
in case 2c, 2 of 2 asked and left the palette and its exceptions alone.

Cost: about 5.3 USD at API prices for 24 runs (case 1: 6 runs 1.7; case 2: 14 runs 2.9;
case 3: 4 runs 0.7), within the limit of 10. No run hit a usage limit. Usage was not
checked before starting: there was no way to read it from the trial's tool, so runs went
two at a time and were watched for limit errors.

Not checked: other providers and models, where writing the test first might matter;
the autonomous level, where the agent integrates the check it adds; a project whose file
allows exceptions; the option to make a check fail only on what a change adds, since
every agent fixed the existing cases; and how often asking about an exception costs the
user attention for nothing. No run tried a mistake that comes back without the user
mentioning it, and the "test" and "project's file" levels of the order were never the
ones chosen.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it checked the change,
the goals and philosophy on `main` after 020, and all 24 runs' final states and answers,
with the transcripts' command order for cases 1 and 3. The trial supports both kept
sentences and the dropped one; the cost adds up. Must-fix: the goals said nothing in
`WORKFLOW.md` helps projects build guarantees, which this change makes false; fixed. Also
fixed: the two adjacent paragraphs could read as opposite orders; "fix what it already
finds" had no limit; the dropped point is now marked as not met; "the check" now covers a
test; case 1's check described more strongly than the regexes it used; what was not
checked. No conflict with `main`; links resolve; no personal data.
