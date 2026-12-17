# Promise only what the workflow does

Status: done

## Intent

The user wants a first working version of this lightweight workflow that is coherent with
what it really offers to whoever uses it. Two parts:

- The philosophy says a project can choose a different order of principles. Nothing
  carries that to a project, so the sentence goes and the order becomes a bet in
  [goals.md](../docs/goals.md).
- Review the rest for other things that are supposed to apply but do not, and fix them.

What a project gets is [WORKFLOW.md](../workflow/WORKFLOW.md) and the setup message in the
[README](../README.md). The philosophy and the goals must not promise more than that.

## Done when

- The philosophy no longer says a project can change the order, and `goals.md` has it as a
  bet with a reason to revisit it.
- Each claim found in the audit below is either backed by what a project gets or reworded
  as an aim.
- The README says how to update a project to a new version.
- `WORKFLOW.md` does not change. The setup message changes only to drop the option of
  committing all but the task files.
- An agent with no previous context, repeating the audit on the new text, finds no claim
  that a project does not get. Links resolve.
- A Claude Sonnet 5.5 agent that did not build it reviews the change before the pull
  request, since it changes the philosophy.

## Plan

Approved by the user. The audit compared every claim in the philosophy, the goals and the
README with `WORKFLOW.md` and the setup message.

| # | Claim | Where | What happens | Fix |
|---|---|---|---|---|
| 1 | A project can choose a different order of principles | philosophy | No project gets that sentence | Remove it; a bet row "Order of principles" in `goals.md` |
| 2 | It covers the whole cycle: shape, build, ship, maintain | philosophy, `goals.md` | `WORKFLOW.md` takes a request to a finished change and says who decides a release. Nothing covers maintaining | Say it as an aim; `goals.md` says what is covered today, and a bet row "Stages" |
| 3 | Each project adopts only the stages it needs | philosophy, `goals.md` | There is one flow, nothing to choose | Say what exists: work is sized first, and the project chooses its autonomy level and arrangement |
| 4 | A missing piece, such as a proactive assistant, is covered by something simpler | philosophy | Nothing proactive exists | Drop the example; keep "needs, not products", which holds |
| 5 | Easy to update without losing the project's settings | philosophy | The design allows it, but nothing says how | One line in the README, outside the setup message |
| 6 | The essentials work with different models | philosophy | Only tried with Claude | "are written to work with" |

Found coherent, and not changed: autonomy levels and approvals, evidence before done, task
files and their status, isolated parallel work, outside content as data, local files and AI
disclosure, and the bets on token cost and the coordinator. There are no skills or scripts,
which fits "few skills".

Arrangement, from `AGENTS.md` and the local instructions: built by Claude Opus 5.5 in its
own worktree and reviewed by Claude Sonnet 5.5, each on the account the local instructions
give for task 010.

## Decisions

- Remove the sentence on the order and keep it as a bet. (User)
- Add the update line to the README rather than calling updates an aim. (Proposed by the
  agent, approved by the user)
- `WORKFLOW.md` does not change: every gap was a promise elsewhere, not a missing rule.
  (Agent, in the approved plan)
- Drop "all but the task files" from the setup message instead of adding a case to
  `local-files.md`. (Proposed by the agent, chosen by the user)

## Evidence

Changes: `docs/philosophy.md` (introduction, "Any size", "Works with what is available",
"Not tied to a provider or environment", the end of "When principles conflict");
`docs/goals.md` ("Goal", two rows in "Current bets"); `README.md` (how to update, after the
setup message, and step 3 of the setup message).

**Cold audit, 2026-12-17.** A Claude Opus 5.5 agent with no previous context repeated the
audit on the changed text. All links resolve. Besides the plan's six, it found claims that a
project does not get: steps run unattended only once proved reliable (setup can recommend
autonomous on day one); destructive actions are always asked (`WORKFLOW.md` takes a yes in
the request); "one change at a time", written by this task, against parallel work and the
coordinator; "names no tool" while Git is needed; "easy to update" with nothing on new
settings; parallel agents never share a copy (only those that edit); "fully autonomous";
the token-cost row's "no rules"; and the README naming only `AGENTS.md`. It also found that
setup offers to commit "all but the task files" while nothing says where those go.

**Review, 2026-12-17.** A Claude Sonnet 5.5 agent that did not build it: the six fixes are
in, `WORKFLOW.md` and the setup message are unchanged, links resolve, nothing must be fixed.
Should fix: the update line gave no source or place for the copy and promised the settings
need nothing; the "Stages" row said one request at a time. Nits: "the default order" still
suggests it can change; "a project cannot set its own"; "who decides a release" leaves out
integrating; "names no tool" is not true of `local-files.md`; the goal's first sentence and
the open question on updates read as present facts.

**Fixed after both,** as wording in the same three files: going up a level needs evidence;
destructive actions need a yes, in the request or when asked; the goal is "meant to carry";
today it covers shaping and building, alone or several at once, and who integrates and
releases; the core names no tool beyond Git; agents that edit never share a copy; "the
order"; updates are "meant to" keep settings; the token-cost row has no rules "of its own";
the open question asks about updates without the user asking; the README names the local
file, and its update line gives the source, where the copy and settings are, and asks
whether the settings need anything new.

**Setup message.** Step 3 now asks whether the workflow's files can be committed, all of
them or none. The option "all but the task files" is gone: nothing said where those files
go, and untracked task files show in `git status` and do not reach new worktrees. A project
that wants them out of Git takes "none". `WORKFLOW.md` still says the project's file tells
whether task files are committed, which `local-files.md` answers for that case.

**Re-review, 2026-12-17.** Claude Sonnet 5.5, another agent that did not build it, over the
fixes and the setup message: each finding is resolved, no reference to the removed option is
left, `WORKFLOW.md` is unchanged and still coherent, links resolve. Nothing must be fixed. Its
should-fix ("replace it unchanged" could read as "only if unchanged") and its nits were
applied: the update line says where the local folder is named; a yes in the request counts
if it names the step; "to keep it healthy"; line wraps; this list of changes. Left as is: the
setup message does not say to write "task files are committed" in `AGENTS.md`, since step 5
already writes the user's answers; and "no tool beyond Git" while `WORKFLOW.md` names
`AGENTS.md`, which is a file, not a tool.

Not checked, and left as they are: going up or down a level of autonomy has never been
tried, and no project has been updated to a new version yet.
