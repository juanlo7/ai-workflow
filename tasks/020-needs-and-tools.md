# Guarantees before instructions, and needs before products

Status: done

## Intent

The user asked whether the philosophy should change after studying software factories
(Lauren Tan's talk https://youtu.be/O_zcc6Xl12g and the pstack plugin; a developer's account
at https://x.com/javsolgar/status/2133109881901130228). Two things we learned make parts of
it too narrow. They are written below, before the change, as the
[goals](../docs/goals.md) ask.

This task writes them down and changes the [philosophy](../docs/philosophy.md) and the
goals to match. It goes before a planned task on setup (014), whose setup depends
on what the philosophy allows. It does not change [WORKFLOW.md](../workflow/WORKFLOW.md) or
the README's setup message: what they will need is listed at the end.

## What we learned

**1. Written instructions are the weakest guarantee.** In the setups studied, quality comes
from the environment, not from rules: each guarantee goes in the cheapest layer that holds
it (the design, then types, lint, tests and CI, then running the application, then written
rules), with human review last. A written rule is the weakest layer, because nothing fails
when an agent skips or bends it. Our own trials agree, though text is weak, not useless:

- In [004](004-cost-and-quality.md) none of three new rules changed what agents did, and in
  [012](012-seen-failures.md) four of six points were dropped for the same reason. Mostly,
  agents already did what the rules asked. 004 left untested whether less capable models
  need them.
- Two of 012's sentences did change behaviour (ports, and where evidence is kept) and stay
  as text.
- 012's case 2 is the one where text could not help: a check failed and an exception was
  the quick way through. 4 of 4 agents added the exception, with the current text and with
  a draft that asked them to report it; the draft only made them call it a decision. The
  rule the check stood for was loosened every time, and nothing failed.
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
- Each agent improvises how to run and look at the application, and nothing makes it keep
  what it saw. In [005](005-coordinator.md) and 012's trial, parallel work collided on a
  port, a screenshot was taken of the wrong server and evidence was left in temporary
  folders. A known way to run the application would not have prevented all of them alone,
  but it is where its own port and its evidence would be settled.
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
  left to later tasks, and listed here.
- A Claude Sonnet 5.5 agent that did not build it reviews it before the pull request.
- The user approves the change to the philosophy and the merge.

## Plan

1. Write what we learned, with the evidence (012's trial, the two sources).
2. Draft the lines in `docs/philosophy.md` and the bets in `docs/goals.md`; check the README.
3. No trial: it changes the design principles, not what agents in projects read. Stop at
   3 USD and ask.
4. Review; pull request; the user approves.

## The change

[philosophy.md](../docs/philosophy.md): "Guarantees before instructions", new, takes in "a
script does it"; "Needs, not products" replaces "Works with what is available".
[goals.md](../docs/goals.md): bets "Core contents" and "Needs", and "First environments"
says those are options. The README is unchanged.

## What later tasks will need

Nothing here changes what agents in projects read. For that:

- **Lasting fixes (planned as 013), `WORKFLOW.md`:** the lasting fix at the highest level that works (design, then a
  check, then a test, and a line of text only for judgment) is this principle applied in a
  project. It needs no other change to the philosophy.
- **Setup (planned as 014), setup message and `WORKFLOW.md`:** setup finds out which needs the project meets,
  writes down how to check a change and how to run and look at the application, and
  recommends a way for what is missing, sized to the project and to the autonomy level it
  recommends. It adds nothing to the project beyond the workflow's own files without the
  user's yes. The setup message names needs, never products.
- **Integrating alone (planned as 015, or whichever task changes the Autonomy section):** say that the
  autonomous level integrates once checks that run without depending on the building agent
  pass, as a need, naming no product.
- **Unattended work (planned as 017):** something that starts agents when the user is not there is a
  need; how is the project's choice.
- **If the core ever ships a script:** the setup message (step 1 downloads one file, step 5
  saves it), the README's update paragraph and [local files](../docs/local-files.md) copy
  only `WORKFLOW.md`, and would have to copy what is in `workflow/`. The script must run
  wherever the project does. Update the "Core contents" bet then.
- **Each of these** updates the "Needs" bet in the goals when it lands.

## Decisions

- Prepared from the user's question on whether tools are necessary. (Agent, 2026-12-17)
- The user agrees with the direction of this task. (User, 2026-12-17)
- Start building. (User, 2026-12-17)
- Two principles changed, no more: a new one and a reworded one, with one sentence moved.
  (Agent)
- "May ship small scripts", not "a script does it": the core ships none today, and setup
  and updates copy one file. (Agent)
- The philosophy names one example of a need, checks that run without an agent, because it
  is the one the autonomous level already depends on. The candidates go in the goals, which
  change often. (Agent)
- The philosophy first stated both principles in the present tense; after the review, as
  an aim ("is meant to"), because `WORKFLOW.md` does neither yet. (Agent, after the review)
- "Needs are required" became "Needs, not products": nothing made a need required. (Agent,
  after the review)

- Approve the philosophy change and merge it. (User, 2026-12-17)

## Evidence

**Checks, 2026-12-17.**

- What we learned was written and committed before the change, and each claim was checked
  against its source: 004's result ("changed nothing that can be told apart from chance"),
  012's kept and dropped points and case 2 (2 of 2 with each text added the exception), the
  README's "not a technical lock", and `.gitignore` as the repository's only enforced rule
  on `main`.
- The new lines name no product, provider, model or this repository. Git is named, as
  before.
- Against [WORKFLOW.md](../workflow/WORKFLOW.md) on `main`: nothing in it says otherwise.
  It names no capability yet, which the "Needs" bet says, so the philosophy states the aim
  and the goals the gap, as the goals do for shipping and maintaining.
- Against the rest of the philosophy: "Any size" (needs are per autonomy level, so a
  project that stays guided needs less), "Leaves no unwanted trace" and "Some actions always
  need approval" (nothing added without a yes), "Simplicity over machinery" and "Not tied
  to a provider or environment" (needs, not products).
- Links in the changed files resolve.
- No trial, as planned. Cost: this thread only, well under the 3 USD limit.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it checked the change
against "Done when", the sources and the rest of the documents. No must-fix. Fixed from it:
what we learned overstated the trials (four of six *points*, and two sentences that did
work); the principles stated as true what `WORKFLOW.md` does not do yet, now an aim; the
title said "required" without saying what that means; the goals did not say that nothing
helps projects build guarantees yet, nor that approvals stay text; the bets did not link
this task or the open question; later tasks named as if they existed; "The change" repeated
the diff; two lines could be shorter. Kept: the links to the two public sources.

The user approved the philosophy change.
