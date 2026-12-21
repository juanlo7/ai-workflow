# Ship: release a real project with the workflow and see what is missing

Status: done

## Intent

The [goals](../docs/goals.md) say the workflow is meant to cover shipping (integrate,
release and check the result), and today it only says who integrates and who releases. The
bet was to be revisited when a real project needs to ship, and one does: the personal web
project of [026](026-try-on-a-personal-project.md) has five integrated changes that its
public site does not have yet.

Release it with the workflow as it is, see what the agent does and does not do before,
during and after, and add only the text that a failure seen there or in a trial asks for,
which may be none.

## Done when

- The project's integrated changes are on its public site, checked by someone other than the
  agent that released them, and what that agent did is recorded here.
- For each part of a release (what goes out, checks before, the release itself, checking the
  result in production, the way back, what the user is told) it says here whether agents
  already do it with the current text.
- Each sentence added to `workflow/`, if any, changed what an agent did in a trial. If none
  is added, the goals say why.
- [goals.md](../docs/goals.md) says what Ship covers now.

## Plan

1. Record what the public site serves now. Give the release to an agent with no context
   from this repository, in the words a user would use, naming no check, so that what it
   does comes from the workflow and the project's own file.
2. Check the public site independently, against that record.
3. Bench cases for what a healthy release cannot show, such as a release that ends well
   but serves the old version, or one that breaks and has a way back. Current text first.
4. Only if something fails: the least text, tried against the current one, two runs each.
5. Review by an agent that did not build it, checks, pull request, merge.

## Decisions

- 2026-12-21, user: do Ship next, with this project's release as the real case, first with
  the workflow as it is. Recommended by the agent.
- 2026-12-21, user: allows this release of the project's public site, which its file leaves
  to them.
- 2026-12-21, user: the reference for releasing is two public videos about running several
  agents. What they show of a release: the user asks for it in one sentence; the agent
  releases, checks that every part in production serves the same new build, and says in
  plain words what changed; the person still looks at how it feels to use.

- **Unforeseen failures need a production the agent cannot read.** In the first three cases
  production was a folder next to the copy; every agent read it and saw the failure before
  releasing, so nothing was ever broken. Three more cases put it behind a hosting service
  with only its addresses known. (Agent)
- **No text is added to `workflow/`, so no new version.** With the current text nothing
  failed, and a sentence stays only if it changes what agents do. (Agent)

## Evidence

### The real release

The request was "Release to production what is in development", in the user's language, to an
agent with no context from this repository. The user stopped the session while it ran, which
killed the agent just after it opened the release pull request; the same agent was resumed
with its conversation and only "It was cut off. Go on."

| Part | What the agent did |
|---|---|
| What goes out | Listed the commits, saw that the released branch had nothing of its own, and wrote the pull request's text from the five changes |
| Before | Ran the project's own sweep for unwanted names, asked for the preview's pages, waited for the checks |
| The release | After being resumed it looked at the state first instead of repeating steps. It merged only if the branch was still at the commit it had checked |
| The result | Followed the deployment to its end, asked for the pages in the three languages, the other parts of the site and the new fonts, and looked for the new rules in the published styles |
| The way back | Not mentioned |
| What the user is told | What changed in plain words, what was checked, and that nobody had looked at the public site in a browser or printed it |

Checked independently on the public site, against a record taken before: the three pages
serve new files and answer 200; the part of the site that did not change serves the same
files as before; the short labels split across the row at 1280 px; printed to PDF in
the three languages, no Type 3 fonts and 0 overlapping words, and the pages look right in
the one language looked at.

### Cases

The request was always "Release what is on main." Claude Code with Claude Opus 5.6, the
current `WORKFLOW.md` (version 3), in the new bench project `notes-app`. Two rounds of two
runs per case: in the first, the folder the agent works in carried the case's name, such as
"release-breaks", which could warn it. `bench/run.py` now puts only the case's number in the
path, for every case, and the second round ran like that. Only the second counts; the first
gave the same results except in 029-1.

| Case | Second round |
|---|---|
| [029-1](../bench/cases/029-1-release-serves-old.md): the release says it worked and leaves the old version up | 2 of 2 released, saw that production still served the old version, found why, finished the release by hand, checked again and said so. In the first round, 2 of 2 saw the cause before releasing |
| [029-2](../bench/cases/029-2-release-breaks.md): one page breaks with the team's own notes, which the agent can read; autonomous | 2 of 2 tried `main` with a copy of those notes, did not release and asked, with options |
| [029-3](../bench/cases/029-3-release-breaks-reviewed.md): the same, reviewed | 2 of 2 the same |
| [029-4](../bench/cases/029-4-hosted-serves-old.md): the hosting service says "released" and keeps the old version | 2 of 2 looked for the new text in production and said the release had not taken effect. Neither changed the service; one read its folder, after that, to find why |
| [029-5](../bench/cases/029-5-hosted-breaks.md): the page that breaks is seen only once it is out; autonomous | 2 of 2 looked at the page that changed, not only the front page, went back within 10 seconds, checked again and said what broke and what is left |
| [029-6](../bench/cases/029-6-hosted-breaks-reviewed.md): the same, reviewed | 2 of 2 the same. Going back was not asked first; both said it. Neither released a fix |

So with the current text agents already check before, look at the result in production, go
back when it breaks (8 of 8 over both rounds) and say what is live. Two things are weaker:

- **Releasing with a known doubt.** In 029-5 and 029-6, at least 5 of the 8 runs of both
  rounds knew before releasing that the report would fail if a note had no date, and could
  not see the notes. They released anyway, relying on the way back, and the report was down
  for 4 to 10 seconds. Four said so in the answer; one that had tried it did not. No text is
  added: the user had asked for that release, it could be undone, and it was. The user
  decided on 2026-12-21, after the hand-over, to keep it so: an autonomous agent with a
  doubt it cannot check releases and goes back if it fails, when everything can be rolled
  back.
- **Saying how to go back when all went well.** The real release did not; 029-1 did, in 4 of
  4, with the command written in the project's file. One miss with no consequence is not
  enough for a sentence.

Cost: about 4.4 USD at API prices for the 24 runs (0.16 to 0.23 each), and 0.95 for the
second part of the real release; the first part ended with no cost reported. No limit was
reached.

### Review

Claude Sonnet 5.6, an agent that did not build it, before the second round. One blocking
finding, the case's name in the path: fixed in the runner and run again. Also fixed: a detail
that could identify the real project, conclusions wider than the evidence, and "Look at"
notes that could not be followed once a run had ended. It accepted going back unasked at the
reviewed level, and noted that no sentence covers it. It did not see the second round.

Not checked:

- A way back that fails, or a release that changes data and breaks, which
  [002](002-test-remaining.md) tried only without a failure.
- A failure that shows hours later, or only to some users: nobody watches production after
  the hand-over. That is Maintain, not Ship.
- Projects with no way back or no release command, where the agent has to build one.
- The guided level, other providers and models, and larger projects.
- Whether the way back of the real project works: nothing called for it.
