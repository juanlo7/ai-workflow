# Guarantees before instructions, and needs before products

Status: building

## Intent

The user asked whether the philosophy should change after studying software factories
(Lauren Tan's talk https://youtu.be/O_zcc6Xl12g and the pstack plugin; a developer's account
at https://x.com/javsolgar/status/2133109881901130228). Two things we learned make parts of
it too narrow. They are written below, before the change, as the
[goals](../docs/goals.md) ask.

This task writes them down and changes the [philosophy](../docs/philosophy.md) and the
goals to match. It goes before task 014 (setup builds the environment), whose setup depends
on what the philosophy allows. It does not change [WORKFLOW.md](../workflow/WORKFLOW.md) or
the README's setup message: what they will need is listed at the end.

## What we learned

**1. Written instructions are the weakest guarantee.** In the setups studied, quality comes
from the environment, not from rules: each guarantee goes in the cheapest layer that holds
it (the design, then types, lint, tests and CI, then running the application, then written
rules), with human review last. A written rule is the weakest layer, because nothing fails
when an agent skips or bends it. Our own trials agree:

- In [004](004-cost-and-quality.md), none of three new rules changed what agents did, and
  in [012](012-seen-failures.md) four of six sentences changed nothing.
- In 012's case 2, a check failed and an exception was the quick way through: 4 of 4 agents
  added the exception, with the current text and with a draft that asked them to report it.
  The draft only made them call it a decision. The rule the check stood for was loosened
  every time, and nothing failed.
- The workflow says so of itself: the README calls it "instructions, not a technical lock",
  and when this task started, the only rule of this repository enforced by something other
  than text was keeping `private/` out of Git, by `.gitignore`.

The philosophy says "when a step is deterministic, a script does it", but that is about the
workflow's own steps, and the workflow ships no script. Nothing says that a rule that matters
in a project should be enforced by the project rather than written down.

**2. "Names no tool beyond Git" hides real needs.** No product is necessary, but some
capabilities are, and the current wording ("a project uses the others it has") lets setup
only use what is already there:

- The autonomous level integrates "once checks pass". For an agent to integrate alone, the
  checks must run without depending on that agent, as a hook or CI does. Nothing says so.
- Each agent improvises how to run and look at the application. In
  [005](005-coordinator.md) and 012 that caused a busy port, a wrong screenshot and evidence
  left in temporary folders.
- Work that starts when the user is not there needs something that starts agents. The goals
  keep it as an open question.

So a project without checks stays without them: setup cannot recommend or set up what is
missing. "The workflow defines needs, not products" still holds; what is missing is naming
the needs and letting setup fill them, with the user's yes.

## Done when

- The philosophy, in a few lines and without naming products:
  - **Guarantees before instructions:** a rule that matters is enforced by the project (its
    design, a check, a test); written instructions are for judgment. The workflow itself
    may ship small scripts for what is deterministic.
  - **Needs are required, products are options:** the workflow names the capabilities a
    level of autonomy needs. A project meets them with what it has; if it lacks one, setup
    recommends a way, and adds it only with the user's yes. Products that were tried can be
    listed outside the core as options, never as requirements.
- The goals table gets the matching bets (what the core may contain; tried options), and
  the README's description ("a short set of instructions, not an application") still holds
  or is updated.
- The change says what we learned that makes the old wording too narrow.
- Nothing contradicts `WORKFLOW.md` as it is on `main`; what `WORKFLOW.md` must change is
  left to 013, 014 and later tasks, and listed here.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the change to the philosophy and the merge.

## Plan

1. Write what we learned, with the evidence (012's trial, the two sources).
2. Draft the lines in `docs/philosophy.md` and the bets in `docs/goals.md`; check the README.
3. No trial: it changes the design principles, not what agents in projects read. Stop at
   3 USD and ask.
4. Review; pull request; the user approves.

## Decisions

- Prepared from the user's question on whether tools are necessary. (Agent, 2026-12-17)
- The user agrees with the direction of this task. (User, 2026-12-17)
- Start building. (User, 2026-12-17)

## Evidence

Not started.
