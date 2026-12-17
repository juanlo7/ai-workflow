# Setup leaves the project able to check and see its own work

Status: building

## Intent

The user wants setup to be as automatic and intuitive as possible in any project, and to
leave it ready for agents to produce quality work with little supervision.

In the setups studied (Lauren Tan's talk and pstack, and a developer who applied them; see
[013](013-lessons-in-structure.md)), what makes agents reliable is the environment: one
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

## Decisions

- Prepared from the analysis the user asked for; not started. (Agent, 2026-12-17)
- Start building. (User, 2026-12-17)
- Built on the account that would normally review it, because the other one was near its
  limit. (User, 2026-12-17)

## Evidence

Not started.
