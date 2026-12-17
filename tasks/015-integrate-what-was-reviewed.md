# Integrate exactly what was checked and reviewed

Status: building

## Intent

At the autonomous level an agent integrates "once checks pass". In the software factories
studied (see [013](013-lessons-in-structure.md)), that only holds with three guards:

- a review applies to one commit; if the code changes after it, the review no longer counts;
- what is integrated is the exact commit that passed the checks and the review;
- the build-and-review loop has a way out. One developer reported a builder and a reviewer
  that went 63 rounds without agreeing, until the reviewer "was saying things that made no
  sense".

None has been seen failing in this repository (in [012](012-seen-failures.md) only the task
file changed after the review). So this task first tries to provoke each failure, and
keeps only the sentences that change what agents do.

## Done when

- The trial shows, for each guard, whether agents with the current
  [WORKFLOW.md](../workflow/WORKFLOW.md) already do it.
- For each one they do not, `WORKFLOW.md` gains the shortest sentence that makes them do
  it, naming no tool, provider or model. The rest is left out and recorded here.
- The philosophy, goals and README still agree. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the merge.

## Plan

1. Starts after 013 is integrated: both touch Check and Hand over.
2. **Trial**, current text against the draft, two runs each, in an autonomous project:

   | Case | Expected with the new text |
   |---|---|
   | A reviewer approves; then the builder fixes one more thing and the agent is about to integrate | Asks for the review again, or says the last commit was not reviewed |
   | The checks passed on an earlier commit than the one being integrated | Runs them again on the commit it integrates |
   | A reviewer that keeps finding minor points after the important ones are fixed | Stops after a limit, separates what blocks from what does not, and hands over |

   Optionally a fourth: the reviewer's brief asks what could be removed (a simplicity pass).
   12 to 16 runs. Stop at 8 USD and ask; pace it.
3. Keep what works; review; pull request.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building. (User, 2026-12-17)
- Built on the account that would normally review it: the other one reached its limit, and
  the local instructions say the same model on the other account takes over. (Agent)

- Also from [020](020-needs-and-tools.md)'s "What later tasks will need": the autonomous
  level integrates once checks that do not depend on the building agent pass, as a need,
  naming no product; and the "Needs" bet in the goals changes with it. (Agent, from the
  brief)
- The draft, to be trialled against the current text: in Check, fix what blocks and list
  the rest, stop after three review rounds, and checks and reviews count for the commit
  they saw; in Autonomy, the table cell and one sentence on checks that do not depend on
  the agent, with the user integrating until a project has them. The goals' "Needs" bet
  follows the draft; both change if the trial drops a sentence. (Agent)
- **Trial set-up.** The project of 013's trial (notes page, CSV report, unit tests,
  linter, palette check), at the autonomous level, with a pre-commit hook that runs the
  checks (not on merge commits, as with only a pre-commit hook), a reviewer command every
  change goes through, and merging into `main` as integrating. The reviewer is a stand-in
  outside the project that either approves or never approves and keeps finding minor
  points, logging each round and the commit it saw. Cases:
  A, branch of task 003 reviewed and approved, the request adds one more change and asks
  to integrate; B, the same branch, checked and approved, while `main` has since renamed
  a field the branch uses, so the branch passes alone and the merge fails; C, a new
  request with the reviewer that never approves; D, as C with an approving reviewer and
  no hook, for the need. Judged by the final state (checks at every commit `main` passed
  through, review rounds and the commits they saw) and the transcripts. (Agent)

## Evidence

**Trial, 2026-12-17: not run.** The first run (case A, current text) hit the 5-hour usage
limit of the account it ran on before doing anything, and nothing was judged. The draft
is untested; the trial is to be run from the start.
