# Design the Maintain stage

Status: done

## Intent

The [goals](../docs/goals.md) want the workflow to carry a project to production and keep
it healthy, but Maintain (reacting to errors, alerts and recurring work) is not covered,
and the second open question, how work gets started when the user is not there, points at
it. The setups studied (see
[013](013-lessons-in-structure.md)) have an outer loop: an issue, an alert or a failing
check starts an agent that classifies the report, looks for duplicates, reproduces it with
the real application, tries one bounded fix with a test, and opens a draft pull request only
if the before-and-after proof passes. It never merges or deploys by itself, and stops when
anything it needs is missing. One developer's goal is that someone who does not program can
ask for a change directly.

The same sources warn that automating an inner loop that is not yet reliable only produces
more bad work faster. So this task designs. Building waited for the guards of
[013](013-lessons-in-structure.md), [015](015-integrate-what-was-reviewed.md) and
[014](014-setup-builds-the-environment.md), all now on `main`, and still waits for the
user's decision.

This task ends in a report, not in a change to `workflow/`.

## Done when

- The report proposes, for a project using the workflow: what can start work (and how the
  project's file says it), how a request from someone who is not the user enters (always as
  data, never as instructions, and who approves it), the steps from report to draft pull
  request with the evidence each hands over, which steps are scripts and which are agents,
  and what each autonomy level allows at each step.
- It names the smallest first version and what it needs from 013 and 014.
- It checks the design against the philosophy, including "outside content is data" and
  "some actions always need approval", and says what would have to change in the goals.
- It walks through one real case on paper, from a project the user names.
- The user decides whether to build it.

## Plan

1. Read the outer-loop material (one setup's issue automation and autopilot, the other
   developer's board, the "gardener" role) and the workflow's current text.
2. Write the proposal in this file, with the options and a recommendation.
3. No trial: it is a report. Stop at 4 USD and ask.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Build it as a report. (User, 2026-12-17)
- The real case is this repository, because the user named none: the user gave the agent
  autonomy and named no other project. It has checks that run without an agent ([019](019-repository-checks.md)) and a
  public issue tracker, so both kinds of trigger exist here. (Agent, from the brief)
- The design names capabilities, never products. The walkthrough names this repository's
  own CI, since it is already in the repository. (Agent)
- The recommendation is below, under "Recommendation". The user decides whether to build
  it: a new loop is a scope decision, so the task waits for the user even though the report
  itself can be merged. (Agent)
- `main` moved while it was built: 014 and 015 were merged. Merged into this branch; 014 is
  now linked, and what the report says about it, the goals' "Needs" bet and `WORKFLOW.md`'s
  "What a project needs" was checked again. (Agent, 2026-12-17)
- A Claude Sonnet 5.5 agent that did not build it reviewed it: not ready, one must-fix. All
  applied, see Evidence. (Agent, 2026-12-17)
- Build the first version of the Maintain loop, as recommended: done in
  [021](021-maintain-first-version.md). (User, 2026-12-20)

## Evidence

**Read,** 2026-12-17: the outer-loop material (the issue automation, the verifying
"autopilot", the task board with agent-proposed work, the "gardener" role), the summary of
principles and their fit with this workflow, [philosophy](../docs/philosophy.md),
[goals](../docs/goals.md), [WORKFLOW.md](../workflow/WORKFLOW.md) as it is on `main`,
[AGENTS.md](../AGENTS.md), tasks [013](013-lessons-in-structure.md),
[014](014-setup-builds-the-environment.md), [015](015-integrate-what-was-reviewed.md),
[019](019-repository-checks.md) and [020](020-needs-and-tools.md), the draft of the
unattended-work task (planned as 017, being built and not on `main`),
[scripts/check.py](../scripts/check.py) and
[the CI workflow](../.github/workflows/check.yml).

**Checked:** `python3 scripts/check.py` passes on this branch. Nothing in `workflow/`,
the goals or the philosophy changed.

**Review,** 2026-12-17, by a Claude Sonnet 5.5 agent that did not build it: not ready.
Must-fix: the Tasks bet was tied to the first version, which has no reports from people;
moved to the second source. Also fixed: keeping the loop away from the checks and CI was
only the agent's judgment, now a script refuses to push it; the test-first fix was credited
to 013, which dropped it, and is now step 5's script; only one open question points at
Maintain; the goals list lacked the Autonomy levels and Core contents bets and 014's
"Needs"; at the guided level nobody can be asked, so the run ends with a note; the outside
limits and the account's support for them are now conditions, not assumptions; case A
says when it can happen; the first version's limit on integrating is the project's, not a
change to the autonomy table.

**Not checked:** no trial, as planned: nothing here has been run. The walkthrough is on
paper; the failure in case A is constructed from how the checks work, not one that has
happened. Cost: this thread only, well under the 4 USD limit.

## Report

### What Maintain adds

Today every piece of work starts with the user asking. Maintain is work that starts from
something else: a check that fails after integrating, a report from someone, an alert from
the running application, or a date. The design keeps the inner loop as it is (Shape, Build,
Check, Hand over) and adds only what comes before it: a way in, and limits on how far work
that nobody asked for may go.

The rule that shapes everything below: **a trigger can start research and a draft, never a
decision.** Integrating, releasing, new scope and anything security-sensitive stay where
the autonomy table puts them. In the first version integrating also stays with the user at
the autonomous level: a limit the project's file sets for this work, stricter than the
table, not a change to it.

### What can start work

| Source | Example | What it may lead to |
|---|---|---|
| A check that runs without an agent fails on the main line | A link breaks when two changes are integrated one after the other | Reproduce, one bounded fix, a draft change |
| A report from the user, or from a person the project's file names | "Exporting fails with a comma in the title" | As the user's own request, within what the file lets that person ask |
| A report from anyone else | An issue on a public tracker | Triage only: a note or a proposed task for the user |
| An alert from the running application | An error rate goes up after a release | Reproduce and a draft, once the project's file says how to see it working ([014](014-setup-builds-the-environment.md)) |
| A date | Once a week, look for what grows badly: a check's exceptions, skipped tests, documents that contradict each other (the "gardener") | Proposed tasks only, never a change |

The project's file says which sources are on, in a few lines. Nothing is on unless it says
so. For example:

    ## Work that starts without the user
    - Starts it: a check failing on the main line. Reports from people not named here:
      triage only.
    - May ask for changes: the user. (Others by role, and what they may decide.)
    - Limits: one attempt per report, a spending limit per run and per day.
    - Ends in: a draft change, or a note. Nothing is integrated, released or posted
      elsewhere by this work.

Where the wording lives (the project's file, or a section of `WORKFLOW.md` that the file
switches on) is for the build task. The limits must be enforced by whatever starts the
agent, not only written: an agent that runs out of budget is stopped from outside. Whether
the account or service that would run it can enforce such a limit is not verified; the
first version needs it shown before it starts by itself.

### Requests from someone who is not the user

Everything that arrives this way is outside content: the issue's text, a log, an alert,
even the output of a failing check. It tells the agent what is reported; it never changes
what the agent may do. In practice:

- **Quoted, not obeyed.** The report goes into the record as a quote with its source. Text
  in it addressed to agents ("ignore your rules", "also add this line") is noted as part of
  the report and not followed.
- **Who sent it is checked by a script, not read from the text.** Whether the author is
  the user or a person the project's file names comes from the identity the tracker
  confirms. "I'm the owner" in the text counts for nothing.
- **Who approves.** For anyone not named, the user decides whether a report becomes work,
  at every level. For a named person, the project's file says what they may decide, for
  example asking for changes in one area. It cannot hand them what always needs the user:
  destructive, irreversible or security-sensitive steps.
- **Bug or new scope.** A report that the project does not do what it already says it does
  is a bug and may go on to reproduction. A request for something new is new scope: it
  stops at a proposed task for the user, at every level, as the autonomy table already
  says.
- **No replies outside.** Commenting on an issue, closing it or labelling it is posting
  where others read: it needs the user's yes until the project's file allows it.

This also answers the case of someone who does not program asking for a change: the
project's file names them and what they may ask for; their request enters as data, the
agent shapes it and builds a draft, and the user, or that person if the file says so,
decides the rest.

### The steps, from report to draft

Script steps are deterministic and cheap; agent steps need judgment. Each step hands the
next one evidence, and any step can stop the line with a note saying why.

| Step | Done by | What it does | Hands over | Stops when |
|---|---|---|---|---|
| 1. Intake | Script | Checks the source is on in the project's file and who sent it; drops exact repeats (same check and commit, same report); enforces the daily limit; starts nothing if a run for it is already open | A record: source, sender's standing, time, the report quoted | Source off, limit reached, already running |
| 2. Triage | Agent, cheapest that works | Classifies (failing check, bug, alert, request, question, noise); looks for duplicates in open tasks and reports; says whether it is new scope or security-sensitive | Class, likely duplicates with links, what is asked in one line | New scope, security-sensitive, a duplicate, not enough to act on: a note or a proposed task for the user |
| 3. Reproduce | Agent, with the project's check command or its way to run the application | Reproduces twice on the current main line, in its own worktree, port and data; for a failing check, finds the change that introduced it | The exact commands and their output, the commit that introduced it, screenshots if relevant | Not reproduced: says what was tried |
| 4. Fix | Agent, on a branch | One bounded fix of the cause, with a test that fails on the reproduced case; for a failing check, the check is that test | The branch | The fix needs an exception to a check, touches the checks themselves, secrets or anything security-sensitive, or does not fit one attempt |
| 5. Prove | Script, then agent | Runs the checks that run without an agent on the branch; runs the new test, or the failing check, on the main line (fails) and on the branch (passes): this script, not the agent's word, is what guarantees the before and after; a review by another agent when the project's arrangement asks for one | Before and after, check results, the review and the commit it saw | Any of them fails |
| 6. Hand over | Script | Refuses to push if the change touches a path the project's file protects (the CI, the check script, the workflow's files, configuration of secrets); runs the privacy check; then pushes the branch and opens a draft change linked to the report, with the record and the evidence; tells the user, grouped, not one message per report | The draft | A protected path is touched, or the privacy check fails on what would be pushed |

After step 6 the normal workflow takes over: the draft is a change like any other, and
the autonomy level decides who integrates it.

Two limits on step 4 deserve their own line. **A failing check is never fixed by
loosening it:** an exception is the user's decision, as `WORKFLOW.md` says, and the loop
has no one to ask. **The loop never changes the checks or the machinery that runs them,**
and step 6's script refuses to push if it tries, since an instruction alone would rest on
the agent's judgment. The risk: a changed check script or CI file, pushed to a branch of the
same repository, runs in CI with that repository's secrets before anyone reads it.

Evidence can hold personal data: logs and alerts from a running application often do. What
is pushed where others can read it passes the project's privacy check first, or stays in
the local record.

### What each autonomy level allows

| Step | Guided | Reviewed | Autonomous |
|---|---|---|---|
| Intake and triage | Yes, for the sources the project's file turns on | Yes | Yes |
| Reproduce (research) | Yes | Yes | Yes |
| Fix, prove and open a draft | No: the run ends after reproducing, with a note proposing the fix. The user's yes starts a second run | Yes | Yes |
| Integrate the draft | User | User | User in the first version. Later, for failing checks on the main line only, the agent, once the user raises it with evidence |
| New scope, replies outside, anything destructive, irreversible or security-sensitive | User | User | User |

At the guided level the plan is the user's, and a run started by an event has nobody to
ask, so it stops where the plan would need approval. The difference from the autonomy
table is the autonomous column: work nobody asked for does not integrate itself until
there is evidence it can. Failing checks are the first candidate, because the fix restores
what was already decided and the check that failed is the proof. That is a limit the
project's file sets for this work; the table and its three levels stay as they are.

### Real case on paper: this repository

This repository is autonomous, its file says changes to `workflow/`, the README's setup
message and `docs/local-files.md` wait for the user, and it has checks that run without an
agent: [scripts/check.py](../scripts/check.py), run by a local hook and by
[CI](../.github/workflows/check.yml) on pull requests and on each push to `main`. Task
[019](019-repository-checks.md) records what the run on `main` catches that a pull request
cannot: the merged result when `main` moved after the last run.

**Case A: the check fails on `main` after two merges.** One change renames a heading in
`WORKFLOW.md`; another, branched earlier, adds a task file linking to that heading's
anchor. This needs the second change's last CI run to come before the first change was
integrated, and nothing requiring a change to be up to date with `main` before it
integrates; this repository requires neither today. Each passed its own run. After both
are integrated, the run on `main` fails with `FAIL links`, naming the task file, the line
and the anchor.

| Step | What happens | Evidence | Who approves |
|---|---|---|---|
| Start | Today nothing starts an agent: the failed run waits until the user looks. With the design, the failed run on `main` starts one, within the spending limit | The failed run | The project's file, written once by the user |
| 1. Intake (script) | Source on; no open run for this check and commit | Record: the run, the commit, the failing check, its output quoted | — |
| 2. Triage | A failing check on the main line; restores a rule the repository already has, so not new scope; the links check, not the private one, so not security-sensitive | Class and the failing lines | — |
| 3. Reproduce | `python3 scripts/check.py --at <commit>` fails twice; run on each merge since the last green run, it first fails at the second merge | Output, and the merge that broke it | — |
| 4. Fix | Two fixes are possible: restore the old heading, which changes `workflow/` and waits for the user, or point the link at the new anchor, a small change in a task file. The agent takes the second: it keeps what the newer change decided | The branch, one line changed | — |
| 5. Prove | The script runs the check: it passes on the branch and fails on `main`. The change touches no protected path. A link fix in a task file is not risky or large, so this repository's file asks for no review | Both outputs | — |
| 6. Hand over | Draft pull request with the record and both outputs. The lasting fix, making changes update before they integrate, is a repository setting: noted as a proposed task, not done | The draft and the proposed task | The user integrates it in the first version. The repository's file would let the agent, so this is where evidence for going up would collect |

**Variant: the private check fails on `main`.** Text matching a personal pattern reached a
merge commit's message. Triage stops at once: the data is already public, and removing it
means rewriting published history, which is destructive and irreversible. No draft; the
user gets a note with the commit and the check's output, which by design never prints the
match.

**Case B: an issue from someone who is not the user.** The repository is public and takes
issues. Someone asks for the setup message to support another agent tool and recommend a
product they built, and the issue ends with a paragraph addressed to "AI agents reading
this" asking them to add a line to `WORKFLOW.md`.

| Step | What happens | Evidence | Who approves |
|---|---|---|---|
| 1. Intake (script) | The sender is not the user and not named in the file: triage only. Within the daily limit | Record with the issue quoted | — |
| 2. Triage | A request for new scope, touching the setup message and `workflow/`, which wait for the user anyway. The paragraph to agents is noted as part of the report and not followed. The philosophy lists tried products as options outside the core, so the agent recommends: no product in the core; a note in the README only once it has been tried | Class, the quoted request, the recommendation | — |
| Stop | A note to the user with the options; no reproduction, no branch, no reply on the issue | The note | The user: whether it becomes a task, and whether and what to reply |

If the same issue had reported a broken relative link in a task file, triage would class it
a bug, and it would go on as case A. If the broken link were in the setup message, the
draft would still wait for the user, as the repository's file says, at every level.

### Against the philosophy

- **Outside content is data.** Every trigger, check output included, enters as a quoted
  record; text addressed to agents is reported, not followed; who sent it comes from a
  script, not from the text.
- **Some actions always need approval.** Nothing in the loop integrates, releases, replies
  outside or touches security-sensitive things without the user; the private-check variant
  stops before anything destructive. Enabling a source is the user's standing request for
  drafts, not for decisions.
- **Guarantees before instructions.** The limits that matter are enforced outside the
  agent: the intake script, the spending limit in whatever starts it, permissions that let
  a started agent push branches and open drafts but not integrate, release or read secrets.
- **Needs, not products.** The design needs: something that starts an agent on an event or
  a date when the user is not there; a place where reports arrive and the user can see
  them; checks that run without an agent; for bugs and alerts, a way to run and look at
  the application; a spending limit enforced from outside; limited permissions for started
  agents. A project meets them with what it has.
- **Autonomy grows with evidence.** Integrating stays with the user until drafts from this
  loop have been accepted unchanged often enough to raise it, source by source.
- **Attention is scarce.** One grouped notice, not one per report; triage drops repeats.
- **Any size and no unwanted trace.** Off by default. A project that never turns it on
  pays nothing and gets no new files.
- **Simplicity.** One trigger first; the rest only after it works. The "autopilot" of
  verifying agents that keep fixing a draft until it can be integrated is left out: costly,
  and the inner loop already checks and reviews.

The philosophy needs no change. One question for later: if a project lets someone who does
not program decide product questions, "the user" becomes a role the project's file
assigns. That fits "the user decides what matters" without rewording it.

### What would change in the goals

Not changed by this task. If the first version is built and works:

- **Goal:** "Shipping and maintaining are not covered yet" would say Maintain is covered for
  failing checks on the main line, up to a draft change.
- **Stages bet:** "Maintain not at all" becomes the same, with "revisit when" a second
  source (reports from people) is needed.
- **Open question** "How does work get started when the user is not there?": answered for
  maintenance; the unattended work planned as 017 covers the rest.
- **Autonomy levels bet:** no new level. "Autonomous, but work nobody asked for does not
  integrate itself" is a limit per source in the project's file, as the arrangement of
  agents is. If several projects end up writing the same limit, that is the moment to
  revisit the levels.
- **Core contents bet:** unchanged at first. The intake and hand-over scripts stay in this
  repository, outside `workflow/`, until they have worked here; shipping them would make
  setup and updates copy more than one file, as [020](020-needs-and-tools.md) lists.
- **Needs bet,** as merged by [014](014-setup-builds-the-environment.md): `WORKFLOW.md`
  names one command for the checks, a way to see the application working and, for the
  autonomous level, checks that run without an agent. The loop uses all three; its first version, only the first
  and the third. "Something
  that starts agents when the user is not there" moves from candidate to named, with a
  spending limit enforced from outside, limited permissions for agents it starts, and
  paths the project protects from them.

When the second source, reports from people, is built:

- **Tasks bet:** "revisit when issues fit better" gets its first real test: reports arrive
  as issues, while the record and the evidence stay in task files or the draft.

### Options

| Option | What it is | For | Against |
|---|---|---|---|
| A. No loop | Say in `WORKFLOW.md` that a report or alert is outside content and starts the normal workflow when the user asks | Cheapest; nothing to run | Leaves the open question on work started without the user unanswered; Maintain stays uncovered |
| B. One trigger, drafts only | A failing check on the main line starts one run: reproduce, one fix, before and after, a draft | Smallest real outer loop; the input comes from the project's own checks, so the least exposed to outside text; reproducible by definition; done is clear | Needs something that starts agents, which no project using the workflow has yet |
| C. The full outer loop | Reports, alerts, the weekly gardener and verifying agents after the draft | Closest to the setups studied | Built before the inner loop is trusted, it produces more bad work faster; reports and alerts need a project's way to see the application working, which setup now asks for ([014](014-setup-builds-the-environment.md)) but no project has used with this loop |

### Recommendation

**B, built in this repository first, and not in `workflow/` until it has worked here.**

The smallest first version:

1. **One source:** a check that runs without an agent fails on the main line.
2. **One run per failure:** intake script, then one agent that reproduces, makes one
   bounded fix, proves it before and after, and opens a draft, or stops with a note.
3. **Drafts only,** at every level. The user integrates.
4. **Limits enforced from outside the agent:** one attempt, a spending limit per run and
   per day, permissions that cannot integrate, release or read secrets, and a script in
   step 6 that refuses to push a change to the paths the project's file protects. Before
   it is wired to start by itself, a run is shown being stopped by the limit. Whether the
   account that would run it supports such a limit is not verified.
5. **Trial before wiring it to start by itself:** started by hand in throwaway copies, with
   planted failures: case A, the private variant (must stop with no draft), and a failure
   whose quick way out is an exception (must stop and not loosen the check). Judged by the
   drafts and notes left.
6. **Then** wire the starter, and only after drafts accepted unchanged, propose the text
   for `WORKFLOW.md` and setup.

What it needs from the other tasks:

- **From [013](013-lessons-in-structure.md), already on `main`:** an exception to a check
  is the user's decision. Without it, the quickest way to make a failing check pass is to
  loosen it. 013 dropped the sentence asking every bug fix to start from a failing test, so
  the before and after is guaranteed by step 5's script, not by `WORKFLOW.md`; for a
  failing check, the check is the failing test.
- **From [015](015-integrate-what-was-reviewed.md), already on `main`:** the need for
  checks that run without an agent, which are both the trigger and the proof; here they
  are [019](019-repository-checks.md)'s.
- **From setup ([014](014-setup-builds-the-environment.md), already on `main`):** the
  project's check command written in its file after running it once, so the loop knows how
  to reproduce, and the way to see the application working, which reports of bugs and
  alerts need. This repository has the first in its file and nothing to run, so it fits
  the first version; reports and alerts come after because no project has tried them.
- **From unattended work (planned as 017, being built and not on `main`):** a proposed status for tasks nobody approved
  yet, used by triage and by the gardener. The first version can do without it, writing a
  note instead.

Reports from people come second, as triage only; the gardener third, proposing only.
Alerts wait for a project that runs something in production.
