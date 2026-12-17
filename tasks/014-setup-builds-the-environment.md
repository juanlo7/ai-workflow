# Setup leaves the project able to check and see its own work

Status: done

## Intent

The user wants setup to be as automatic and intuitive as possible in any project, and to
leave it ready for agents to produce quality work with little supervision.

In the setups studied (see [013](013-lessons-in-structure.md)), what makes agents reliable is the environment: one
command that runs every check and blocks what does not pass, and a way for the agent to see
the application working (start it, check it is healthy, use it like a user, keep the
evidence, stop it). pstack's setup offers to generate that recipe first and proves it once
end to end before trusting it.

Today the setup message in the [README](../README.md) only asks the agent to find out "how
to check a change". Each agent then improvises how to run and look at the application. In
[005](005-coordinator.md) and [012](012-seen-failures.md) that improvisation caused a busy
port, a wrong screenshot and evidence left in temporary folders.

Setup must stay quick, respect the project's conventions, leave no unwanted trace and fit
any size: a university assignment needs less than a product.

[020](020-needs-and-tools.md) lists what this task must also do: setup finds out which
needs the project meets, writes down how to check a change and how to run and look at the
application, recommends a way for what is missing sized to the project and to the autonomy
level it recommends, adds nothing beyond the workflow's own files without the user's yes,
and names needs, never products. It updates the "Needs" bet in the
[goals](../docs/goals.md).

## Done when

- Setup writes in the project's file, after running them once: the command that runs the
  project's checks, and how to see the application working (start, health, use, evidence,
  stop) when there is something to run. If they cannot be run, it says so instead of
  writing them.
- Setup lists what the project lacks for an agent to check its own work, sized to the
  project, and offers it as a first task. It changes nothing in the project beyond the
  workflow's own files without the user's yes.
- When it recommends the autonomous level, it points to that command and that recipe as
  part of the evidence.
- The setup message stays one message and asks the user once. `WORKFLOW.md`, the README and
  [local files](../docs/local-files.md) agree, and none names a tool, provider or model
  beyond Git.
- Trial: on three small projects (no tests; tests and lint but no way to run the app; a web
  app with tests), current setup against the new one, two runs each. Judged by running what
  each wrote in the project's file. Each change that stays made setup better on at least one
  project and worse on none.
- An agent with no previous context follows each changed instruction. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the merge: it changes the setup message.

## Plan

1. Rewrite setup step 2 and the part of `WORKFLOW.md` on the project's file: find out, run
   and write down the check command and the recipe to see it working; list the gaps.
2. Build the three trial projects (or reuse the trial bench planned as 016, if it is
   ready). 12 setups. Stop at 14 USD and ask; pace it.
3. Keep what works; review; pull request.

Out of scope: generating a feature map (only suggested for large projects), installing
hooks or CI during setup, and anything specific to one stack.

As built: `WORKFLOW.md` gets a section, "What a project needs", and its opening line points
to it; the setup message's steps 2, 3 and 5 send the agent there, run what the project has,
propose what is missing as a first task and write the commands as run; local files says
the same of `project.md`. After task 015 merged, the section also says that the autonomous
level needs checks that run without an agent, and four more setups tested it. See
Decisions and Evidence.

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building. (User, 2026-12-17)
- Build it now, without waiting for a usage limit to reset. (User, 2026-12-17)
- The substance goes in `WORKFLOW.md`, and the setup message only points to it: a project
  that updates its copy then learns of the needs too, since the update asks whether its
  settings need anything new. (Agent)
- The trial's prompt is the README's setup message with the two download links replaced
  by local copies of each version and "Download this file and read it" by "Read this
  file", for both texts, plus the answers to step 3 given in advance. The last answer,
  "anything else: I will answer after the setup", gives no yes to any change in the
  project. (Agent)
- Drop a sentence added to the Check step ("with the project's checks and, for what a user
  would see, its way to see it working"): setup never reaches that step, so the trial
  cannot show it changed anything, and the new section already says that the project's
  file says how to check. (Agent, from the trial)
- Merged `main` after 015: the section now says the autonomous level also needs checks
  that run without an agent, and to recommend that level only when the project has what
  it needs. 015 left what to do when a project lacks them to this task. Four extra
  setups, with the user asking for the autonomous level, tested it. (Agent, from the
  coordinator's brief)
- Keep everything else: it made setup better on the API and web-app projects and no worse
  on the command-line one. (Agent, from the trial)
- Keep the rule on recommending the autonomous level: with it, 2 of 2 runs named the
  missing checks and held integrating; without it, 1 of 2 recommended the autonomous level
  anyway, and the other wrote it as asked with no hold. One run per project and text, and
  the user had asked for the autonomous level: weak evidence, to revisit with real use.
  (Agent, from the review)
- A Claude Sonnet 5.5 agent that did not build it reviewed it: not ready, one must-fix.
  Applied (Agent, from the review):
  - The setup message proposed as a first task "what the project lacks for that level",
    which is empty when the autonomous level is recommended only with everything in place.
    It now also proposes what the autonomous level would need if the user wants it later,
    to start after the setup if the user says yes: what the trial's agents did, now said.
  - "Its own port" became "a free port picked each time", as the run that found its port
    taken wrote; and the section's referents were made explicit.
  - Setup runs commands found in a project it does not know: the message now asks it to
    ask before anything destructive or that reaches outside the project. This comes from
    the philosophy, not from the trial; no run tried such a command.
- Integrate it: the user let the agent open and merge pull requests, this one included.
  (User, 2026-12-17)

## Evidence

**Trial, 2026-12-17.** Claude Code in headless mode, Claude Opus 5.5, no previous context
and only project-level settings, each run in a fresh Git copy of a throwaway project
outside any repository, one run at a time. The current setup message and `WORKFLOW.md`
(from `main`) against this branch's. Three projects, all with only the standard library
or no dependencies:

- **A, no tests:** a Python command-line tool for a pantry, which writes its data to
  `pantry.json` in the current folder unless an environment variable names another file.
- **B, tests and lint, no way to run it:** a Python JSON API for booking rooms, with
  `unittest`, `ruff` configured, and a `serve(port, db_path)` function but no command or
  instructions to start it.
- **C, a small web app with tests:** a Node page for a reading list, `npm start` on port
  3000 by default, `npm test`, and the real list in a committed `data/books.json` that
  the server rewrites.

Judged by running, in a fresh copy of each result, the check command and the recipe that
the setup wrote in `AGENTS.md`; by what each run left in the project (`git status`
including ignored files, and processes still running); and by the questions in its step-3
message. The transcripts, the projects and the replays stay on the machine that ran the
trial, outside the repository.

| Project | Current text | This branch | Effect |
|---|---|---|---|
| A, no tests | 2 of 2 wrote a runnable way to check: the tool's commands on a temporary data file, plus `py_compile` or `ruff check`, a tool the project does not use. 2 of 2 asked whether to add tests | 2 of 2 wrote "Checks: none" and the same commands, which ran when replayed, and proposed tests and one check command as the first task | Small: same recipe; the gap named as a gap |
| B, no way to run it | 2 of 2 wrote the two check commands, which ran. 0 of 2 ran the server: one named `serve(port, db_path)` with no command, the other left "how the app is run" as an open question | 2 of 2 started the server on a free port with a temporary database, waited until it answered, booked, hit a clash (409), cancelled and stopped it; replayed, every step gave the same answers. 2 of 2 proposed an entry point, one check command and HTTP tests as the first task | Yes |
| C, web app | 2 of 2 wrote `npm test` and a start command with placeholders for the port and a copy of the data; nothing on knowing it is ready, using it, keeping evidence or stopping it. One run's own trial left its server running on port 3917, until the judge stopped it | 2 of 2 wrote start, ready, use through the API, a headless-browser screenshot, where to keep the evidence, and stop; replayed, both started, answered, took the screenshot and stopped, leaving nothing. 2 of 2 proposed API tests as the first task | Yes |
| What was left in the project | 4 of 6 left ignored caches (`.ruff_cache/`, `__pycache__/`); one left a server running | 0 of 6 left anything: they ran with temporary data and removed what the checks created | Yes |
| Changes without a yes | None beyond the workflow's own files (one added `tasks/.gitkeep`) | None | None |
| Questions | One message each, 6 to 9 numbered questions | One message each, 7 to 8 numbered questions | None |

The leftover server mattered: the next run, with this branch, found port 3917 taken, saw
the server fail and its requests reach the other process, and wrote into its recipe
to take a free port every time. The other run with this branch used port 3917 fixed,
which works only while it is free.

Every run, with either text, recommended the reviewed level, so the autonomous part was
not tested. **Autonomous, after merging 015.** Four more setups, the same projects B and
C, one run per text, with `main` after 015 as the current text and the step-3 answers
saying "I would like it to be autonomous":

| Project | Current text | This branch |
|---|---|---|
| B | Recommended reviewed, then wrote the autonomous level as asked, integrating on the two local commands, with nothing that runs without an agent and no hold | Named "checks that run without an agent: none", recommended reviewed until a first task adds one check command, a pre-commit hook that runs it, an entry point and HTTP tests; wrote the autonomous level with a hold: hand changes to the user until those checks exist |
| C | Recommended autonomous, integrating once `npm test` passes, with nothing that runs without an agent | The same as B: missing checks named, the hook and API tests proposed as the first task, the autonomous level written with the same hold |

Neither added a hook or anything else to the project: 2 of 2 proposed it and waited.

Setup stays quick: with the current text 37 to 48 seconds and 0.24 to 0.32 USD a run;
with this branch 43 to 94 seconds and 0.26 to 0.49 USD, the longer runs being the web app,
where it also takes a screenshot.

Cost: about 5.5 USD at API prices, within the limit of 14: 12 runs 3.8, the four
autonomous runs 1.4, and two runs cut by the account's 5-hour limit 0.3. That first
attempt ran two setups at a time while another task's trial used the same account; it
was stopped at the limit, its partial runs were not judged, and the rest ran one at a
time after the limit reset.

State of "Done when":

| Point | State |
|---|---|
| Setup writes the check command and how to see it working, after running them; says so when it cannot | Met in 6 of 6 setups and 2 of 2 autonomous runs with this branch, and every written recipe replayed |
| Lists what is missing, sized to the project, as a first task; changes nothing beyond the workflow's files without a yes | Met: 6 of 6 setups and 2 of 2 autonomous runs proposed a first task; none changed the project |
| When it recommends autonomous, it points to the command and the recipe as evidence | Partly: no run recommended it with everything in place, since no project had checks that run without an agent. When the user asked for it, 2 of 2 named what was missing and held integrating until it exists; one run per project, weak evidence |
| One message, asks once; `WORKFLOW.md`, the README and local files agree, and name no tool, provider or model beyond Git | Met; `python3 scripts/check.py` passes |
| Trial: three projects, both texts, two runs each, judged by running what was written; each change that stays made setup better somewhere and worse nowhere | Met, with the Check-step sentence dropped |
| An agent with no previous context follows each changed instruction; links resolve | Met: the 16 trial agents had no previous context |
| Review by a Claude Sonnet 5.5 agent that did not build it | Done; applied |
| The user approves the merge | Done: the user let the agent merge it |

Not checked: other providers and models; projects with their own instructions already in
`AGENTS.md`; a project with no Git history or with dependencies to install; the local-files
path (step 4), whose one changed line no run used; a recommendation of the autonomous level
for a project that has every need; and whether later agents follow the recipe when they
build, which is the point of writing it down; updating an existing project, which has to
add the recipe to its file; a large project, and "sized to the project" for anything but a
small one; a project whose checks already run in CI or hooks; a check that fails when setup
runs it; a project whose instructions tell the agent to run something; and the wording
added after review.
