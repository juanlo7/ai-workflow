# Fix what the review of 007 and 008 found

Status: checking

## Intent

Tasks [007](007-agent-setup.md) and [008](008-accounts.md) changed `WORKFLOW.md`, the
README's setup message and `local-files.md` without a review by an agent that did not
write them. The user asked for that review, as this repository's arrangement now requires.
This task fixes what it found. Nothing new: only clearer text for what 007 and 008 already
decided.

## Done when

- A cold agent setting up a shared project knows where the accounts go, and what to do
  with the answer to "is the arrangement for everyone or only for you".
- "Working with other agents" reads without the ambiguities the review found: who may change
  the arrangement for a task, an excluded account against a request, and a file that
  covers only some roles.
- The arrangement paragraph is split by topic, with nothing added.
- The README's nits are fixed and 008 is marked done.
- An agent with no previous context, given the changed text, reads each point as intended.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request.

## Plan

Proposed by the agent and approved by the user. Findings from the review, with the fix the
agent recommends for each:

1. **Where accounts go in a shared project** (must fix). README step 5 points to
   `local-files.md` for the accounts alone. `local-files.md` gets one line: a project that
   commits the rest can use it for one local file with the accounts, without the copy of
   `WORKFLOW.md` or `tasks/`.
2. **What the answer to "for everyone?" changes** (must fix). `WORKFLOW.md`: if it is only
   for the user, all of it goes in the private place. README step 3 asks both questions:
   whether others share `AGENTS.md` and, if so, whether the arrangement is for them too.
3. **A request against an exclusion** (should fix). "The user's request can change it for
   that task, except an exclusion: ask first." Also makes clear that a request comes from
   the user, not from another agent, as 007's run showed agents already assume.
4. **"Says nothing" in two senses** (should fix). Reorder: if the file says nothing about
   a role, choose and say what you chose; if you cannot follow what it says, use what it
   says takes over and say so; if nothing does, ask before going on.
5. **One long paragraph** (should fix). Split in two: what the file can say and how to
   follow it; then accounts, sharing and suggesting changes.
6. **README, "How it works"** (nit): accounts go in a file only the user reads if others
   share the project.
7. **README step 3** (nit): "confirm both" becomes "confirm them".
8. **Task 008** (nit): status "done".

Check: one agent with no previous context reads the new text and answers, for each of
points 1 to 4, what it would do; then the review.

Arrangement for this task, from `AGENTS.md` and the local instructions: built by Claude
Opus 5.5 in this worktree, reviewed by Claude Sonnet 5.5, on the accounts the local
instructions give for task 009.

## Decisions

- The plan is approved, with the fixes as listed. (User)
- Step 5 of the README also points to `local-files.md` and moves the arrangement when it is
  only the user's, or it would contradict fixes 1 and 2. (Builder)
- An exclusion and a request: "never use it, unless you asked and the user allows it for
  that task", in one sentence, so the two no longer read as a contradiction. `local-files.md`
  says which of its lines an accounts-only `project.md` keeps. Both left open by the
  builder, within the approved fixes 1 and 3. (Agent that shaped the task)

## Evidence

The review that found these points: a Claude Sonnet 5.5 agent with no previous context,
2026-12-17, over `git diff 11b7c09 origin/main -- workflow/ README.md docs/`. It also
checked and found fine: no provider, model or tool named in `workflow/`, links resolve,
the two rows of `goals.md` match the evidence, nothing conflicts with the philosophy, and
every rule traces to evidence in 007 or 008.

**Changes.** `WORKFLOW.md`, "Working with other agents": the arrangement paragraph is split
in two, what the file can say and how to follow it, then accounts, sharing and suggesting
changes; only the user's request changes it for a task, and not an exclusion without asking;
a role the file says nothing about comes before what to do when it cannot be followed; if
the arrangement is only the user's, all of it goes where only the user's agents read it.
README: "How it works" says accounts go in a file only the user's agents read when others
share the project; step 3 says "confirm them" and asks whether the arrangement is for the
others too; step 5 writes the accounts, and the arrangement if it is only the user's, as
`local-files.md` describes. `local-files.md`: a project that commits the rest can use it for
one local file only. Task 008: status "done".
