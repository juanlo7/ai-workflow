# Fix what the review of 007 and 008 found

Status: waiting for user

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
`local-files.md` describes. `local-files.md`: a section "Only what is personal", for a
project that commits the workflow's files but keeps the accounts local. Task 008: status
"done".

**Cold check, 2026-12-17.** A Claude Opus 5.5 agent with no previous context read only the
changed `WORKFLOW.md` section, the README's setup message and `local-files.md`, and said what
it would do in six cases. All six as intended, quoting the deciding sentence: shared
arrangement in `AGENTS.md` and accounts local; all of it local if only the user's; an
excluded account only with the user's yes; a role the file leaves out, choose and say so; an
unavailable provider with nothing named, ask; another agent cannot change the arrangement.
It found `local-files.md` contradicting itself in the accounts-only case (which file is the
project's, which lines go in `project.md`, a final check that would fail), and that a
request naming an excluded account should not need a second question.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it: the eight fixes are
in and within the plan, nothing must be fixed. It found the same weak spots in
`local-files.md` (a setup could link over an uncommitted `AGENTS.md`; the check after setup
would fail), "what it says" used twice in one sentence, and that a role or exclusion written
in the personal file might not count as the project's.

**Fixed after both.** `local-files.md` replaces the paragraph with a section "Only what is
personal" that says how steps 1, 2 and 5 differ. `WORKFLOW.md`: "use the replacement it
names"; an exclusion is lifted by the user "in the request or when you ask"; the personal
file "counts as part of the project's file". README step 5 reads more directly.

Not changed, and why: how an agent tells a request the coordinator passes on from the
coordinator's own idea (the brief already carries the user's request, and no run has shown
a problem); where a "what takes over" rule goes when it names accounts (with the accounts,
as the rest of the text implies); the order of README steps 4 and 5 (it can be followed).

**Re-review of those fixes, 2026-12-17.** Claude Sonnet 5.5, another agent that did not
build it: each fix resolves its finding, and a cold setup agent could follow "Only what is
personal". Nothing must be fixed. One should-fix and three wording nits, all applied: the
accounts must not be mentioned in anything committed or pushed; a file pointing to
`AGENTS.md` also counts as committed; which list "the list" is; and the sentence on the
personal file split in two. Not run: a real setup with the new section.
