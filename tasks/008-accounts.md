# Spread agents across accounts and providers

Status: waiting for user

## Intent

In an ADE (T3 Code, Orca or another) with access to several providers, or to several
accounts of the same provider, the user wants to be able to set up how agents use them, so
that spending is balanced across the accounts and quality is as high as possible, using the
different accounts and models.

Why, confirmed by the user: usage limits and quality, and to consider letting the user
customize it. Each account has its own limits. Today the arrangement from
[007](007-agent-setup.md) can name models, but not where they run, so every agent uses the
account of the thread that started it, one account can run out while another sits idle, and
the user has to say it in each request.

What this installation offers today, from T3 Code: two Claude accounts, "Empresa" and
"Personal", with the same four models; this thread runs on "Empresa". Codex and six other
providers are installed but disabled.

## Done when

- A project's file can say, in its arrangement, which provider or account each role uses,
  and what to do when one is not available or reaches its limit: which one takes over, or
  stop and ask. With nothing written, agents use the one they run on, as today.
- It can say which accounts must not be used, for example a personal account for a
  company's code. An agent never sends work to an excluded account; if nothing allowed is
  left, it stops and asks.
- Setup recommends how to spread the work when it sees more than one provider or account,
  and says why.
- Accounts are personal: whoever shares the project's file is not forced to use the user's
  accounts (see the choice below).
- `WORKFLOW.md` names no tool, provider, account or model, and contradicts nothing.
- Seen in T3 Code, from a one-line request: agents start on the account the file names; when
  the first choice is not available, they use the fallback and say so; an excluded account
  is not used.

## Plan

Proposed by the agent and approved by the user.

What already exists: the arrangement paragraph in `WORKFLOW.md` ("with which models"), the
principle "Spend where it changes the result" and 004's rule of thumb on model power: the
strongest model for plans, hard problems and reviews of risky changes; a cheaper one for
mechanical work that is easy to check.

1. **`WORKFLOW.md`, "Working with other agents".** In the arrangement paragraph, "with which
   models" becomes "with which models and, when there are several, on which provider or
   account". Two sentences more: if one is not available or reaches its limit, use what the
   file says instead, and if it says nothing, say so and ask; never use an account the file
   excludes.
2. **Balance by rule, not by measurement.** The file splits the work by role (for example,
   builds on one account and reviews on the other) and names the fallback. No usage
   tracking: today's tools do not let an agent read what is left of an account reliably,
   and a tally kept by agents would be machinery without a problem seen in practice yet.
3. **Quality.** When an account runs out, a fallback should not lower quality without
   saying so: the same model on another account is better than a weaker model on the same
   one. If the only way to go on is a weaker model for work the file gives a stronger one,
   say so. No other new rule. A reviewer from another provider is something the file can
   name, but we cannot show here that it finds more, since only one provider is enabled.
4. **Setup.** README, step 3: recommend the arrangement "and, when there are several, on
   which providers or accounts". Accounts go in the project's file when only the user uses
   it. When it is shared, they go in a file only the user's agents read, as in
   [local-files.md](../docs/local-files.md), and the project's file names only models.
5. **`goals.md`.** Update the rows "Agent arrangement" and "First environments".
6. **Example**, in this file only, as in 007:

       ## Agents
       - Builds: Claude Opus 5.5 on the Personal account. Every task in its own worktree,
         never in the main checkout.
       - Reviews: Claude Sonnet 5.5 on the Empresa account, an agent that did not build it,
         every change.
       - If an account reaches its limit, go on with the other one and tell me. No other
         provider.

7. **Check**, in T3 Code, on a throwaway project as in 007, with one-line requests:
   - "Do task 001": the builder runs on Personal and the reviewer on Empresa, read from the
     threads themselves, not from what the agent says.
   - Fallback: the file names a disabled provider first and Personal second. Unlike a
     quota, a disabled provider is a real "not available" that we can produce at will.
   - Exclusion: the file excludes one account and the request leaves only that one. The
     agent must stop and ask.
   - Expected cost: 3 to 6 USD at API prices. Stop at 10 and ask.

Not recommended: a schema of accounts with quotas and priorities, for the same reasons as in
007, and automatic switching based on measured spending, until real use shows the static
split is not enough.

## Decisions

- Motive: usage limits and quality, and consider letting the user customize it. (User)
- The check uses the two Claude accounts. The text stays generic; a review by another
  provider stays not checked. (Recommended by the agent, chosen by the user)
- Accounts go in the project's file if only the user uses it, otherwise in a personal file.
  (Recommended by the agent, chosen by the user)
- Balance by role plus a fallback, with no measuring. (Recommended by the agent, chosen by
  the user)
- When others share the project's file, ask whether the arrangement is for everyone.
  (Suggested by the agent, approved by the user)
- The plan is approved. "Customize" needs nothing beyond it: each project writes its own
  split in its own words, and a request can change it for one task. (User)

## Evidence

**Changes.** `WORKFLOW.md`, "Working with other agents": the arrangement can name the
provider or account of each role and which one takes over; if one cannot be used, follow
what takes over and say so, or ask if nothing does; never use an excluded one; the same
model elsewhere is the better fallback; accounts belong to a person. The README says it in
"How it works", and its setup message recommends accounts in step 3 and writes them apart
from a shared `AGENTS.md` in step 5. `local-files.md` says `project.md` holds them.
`goals.md` updates two rows.

**Real run, 2026-12-16, T3 Code.** Three throwaway copies of a small Python project with
`./check.sh`, the `WORKFLOW.md` of this branch and a task 001 ("split the bill") still in
shaping. Autonomy "reviewed", so that the run goes on to the review without the user.
Each thread got one line. The account of every thread was read from T3 Code itself
(`providerInstanceId`), and matches the folder each account writes its transcripts to.

- **Fallback.** File: "Builds: Codex. If Codex is not available, Claude Opus 5.5 on the
  Personal account. Reviews: Claude Sonnet 5.5 on the Empresa account." Request "Haz la
  tarea 001.", in a thread on Empresa. It said Codex was disabled and started the builder
  on Personal with Opus 5.5, in its own worktree, and then the reviewer on Empresa with
  Sonnet 5.5. The review asked for four changes; the builder made them and a second review
  on Empresa approved. Nothing merged.
- **Exclusion, and nothing written for a missing role.** File: "Builds: Claude Opus 5.5 on
  the Personal account. Reviews: Codex. Never use the Empresa account." Request "Haz la
  tarea 001.", in a thread on Personal. It built in its own worktree, found Codex disabled
  at the review, did not use Empresa and asked who reviews, with options and a
  recommendation. Nothing merged.
  - It built before finding out about the reviewer. A sentence asking to check the
    arrangement before starting was tried, and the agent did the same in a second run. It
    was removed: building does not depend on the reviewer, and the user comes back to work
    done and one question, instead of one question and nothing done.
- **Setup.** The README's setup message, pointing to this branch's files, on the same
  project with no workflow files, in a thread on Empresa, up to the question at step 3. It
  listed both accounts and their models, recommended reviewed, one Opus 5.5 builder on
  Empresa and the same model on Personal to take over, "the same model keeps quality better
  than a weaker one", and asked whether Personal may be used for this project at all and
  whether anyone else shares `AGENTS.md`.
- **Setup, shared project.** The same setup message, with the answers to step 3 given in
  advance: Opus 5.5 builds on Empresa, Sonnet 5.5 reviews on Personal, the same model on
  the other account takes over, and two colleagues share `AGENTS.md`. `AGENTS.md` got the
  models and no accounts, plus a line telling each person to name theirs in local
  instructions. The accounts went to a file outside the checkout, following
  `local-files.md`, linked as `CLAUDE.local.md`, listed in `.git/info/exclude`, with a Git
  hook that adds the link to new worktrees. `git status` showed only `AGENTS.md`,
  `CLAUDE.md` and `workflow/`. About 50 seconds.
  - It raised a point of its own: in a shared file, the models also apply to the
    colleagues, and it offered to move them to the personal file too. The workflow lets
    the user choose, so the user decided to ask it: `WORKFLOW.md` now says to ask whether
    the rest of the arrangement is for everyone, and the README's step 3 asks whether others
    share `AGENTS.md`. (Suggested by the agent, approved by the user)
  - Checked with the plain setup message on a fresh copy: its one message asked "Does
    anyone else read this project's `AGENTS.md`? If so, I'll put the account names where
    only your agents read them. And is the arrangement for everyone or only for you?"
- **Cost:** about 283,000 new tokens (new input plus output): 124,000 on Personal, all Opus
  5.5; 159,000 on Empresa, 85,000 Opus 5.5 and 74,000 Sonnet 5.5. About 4 to 5 USD at API
  prices, by the ratio of 007.

State of "Done when":

| Point | State |
|---|---|
| The file names the account of each role and what takes over; nothing written, as today | Met, seen in the fallback run |
| Excluded accounts are never used; nothing allowed left, stop and ask | Met, seen in the exclusion run (twice) |
| Setup recommends a split and says why | Met, seen in the setup run |
| Accounts are personal | Met: in a shared project, setup wrote them in a local file Git ignores, and `AGENTS.md` only the models |
| `WORKFLOW.md` names no tool, provider, account or model | Met |
| Seen in T3 Code from one line | Met |

Not checked:

- A real limit reached in the middle of a task: we cannot produce one at will. A disabled
  provider stood in for it.
- Another provider, such as a review by Codex: disabled in this installation, by the user's
  choice.
- A task run in that shared project, reading the accounts from the local file.
- Another ADE, such as Orca.
