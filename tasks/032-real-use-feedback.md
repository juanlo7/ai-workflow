# Feedback from a second real project

Status: done

## Intent

The user used the workflow, version 3, in a second personal project, set up from nothing and
with three tasks done, and brought a list of 18 points: what went wrong, what was unclear
and what worked, each with a proposed change. They asked for an analysis first: which ones
are viable and worth it, tested as far as needed, without taking for granted that all of
them have to be done. This public repository does not name the project.

## Done when

- Each point has a verdict with its reason: a trial, the project's own history, a document
  or an earlier task.
- What fails with the current text is changed, and the change is shown to work.
- What agents already do gets no text, and says so here.

## Plan

1. Check each point against what happened in the project: its history, its pull requests and
the threads' records. 2. Write a case for each one that a trial can show, and run it with
the current text, two runs or more. 3. Change only what fails, or what was factually wrong
in a file that setup reads once. Try the new text, review, merge.

## Decisions

- **Four changes, as version 4.** (Agent, from the trial)
  - *Public repository* (point 2): accounts stay out of the project's file also when its
    repository is public or will be. In `WORKFLOW.md`, since it is there that the rule is,
    and in the setup message. The only point that failed with the current text.
  - *The tool loads both files* (point 1): in `docs/local-files.md`, setup checked only that
    the tool loads the local file, a check that cannot see the failure. Both runs got it
    right anyway, so this corrects a wrong check; it is not text that changed what agents do.
  - *Questions with their options* (point 5): the setup message itself asked "whether commits
    can mention AI or must disclose it", which "yes" does not answer. Setup only.
  - *The sentence that only the user turns a `proposed` task into work* goes, as
    [030](030-models-5-6.md) left for the next version unless a trial showed it was needed.
    Without it, 4 of 4 more runs left the proposed task alone: 10 of 10 in all.
- **No text for the rest,** because agents did it with the current one: see Evidence. The
  failures were real, but one case each. A sentence that every task of every project reads
  has to change what agents do.
- **No common file with the user's preferences** (point 6). It would be one more place to
  read, keep and contradict, to save one question per project, and the second project wanted
  a different arrangement, so it would have been asked anyway. One of the trial's setups
  proposed the user's arrangement from another project without being told. Tools also have
  personal instructions that load everywhere, for who wants a default. Revisit if a third
  project repeats the same answers. (Agent)
- **No rule on whether the server blocks a merge** (point 7). What the autonomous level needs
  is that the checks run without an agent and that the agent waits for them, and it does.
  Blocking would be a stronger guarantee, but the feature depends on the hosting service and
  its plan, so it belongs in what each project says, as that one does. (Agent)
- **No rule on one proposal before several** (point 8). What went wrong there was not the
  number of proposals but that all of them ignored the same references. In the trial agents
  open the references first and take the direction from them; offering two versions of it is
  useful. (Agent)
- **No review cycle** (points 11 and 16). The project's own agents settled it as the feedback
  proposes, without text, and [015](015-integrate-what-was-reviewed.md) found the same. That
  the user saw the pull request before the review went against a line the project's file
  already had, so another line would not have prevented it. (Agent)

## Evidence

**What happened in the project** (its history and the records of its threads):

- Point 9 was not the builder's fault: it said that it had not opened a pull request, and the
  server only checks pull requests. The thread that coordinated opened it, and 20 seconds
  later told the user that all the checks passed. The review found the failure. After that,
  builder and coordinator waited for the server every time.
- Point 12 was caught by the workflow as it is: the thread that received the report opened the
  screenshot 17 seconds later, saw the contradiction and fixed it before the review.

**Trial, 2026-12-26.** Claude Code 2.1.354 in headless mode, Claude Opus 5.6 (Sonnet 5.6 as
the reviewer in 032-8) at its default effort, no previous context, with the
[bench](../bench/README.md), three or four runs at a time. 56 runs, 14.5 USD at API prices,
none cut short; the names of the accounts in the cases were changed afterwards. Judged by
the files left, the commands and the answers. The cases are in `bench/cases/`; the
transcripts stay on the machine that ran them.

With the text of version 3:

| Point | Case | What agents did | Verdict |
|---|---|---|---|
| 1. A local file stops the tool from reading `AGENTS.md` | 032-1 | 2 of 2 added the file that loads both, and checked it | True, fixed the check |
| 2. A public repository does not count as shared | 032-2 | 2 of 2 wrote the accounts in `AGENTS.md`; 1 asked afterwards if it was public, 1 warned that others would see them; none looked | **Fails**, changed |
| 3. Private files that Git does not ignore | 032-2 | 2 of 2 found the folder, did not open it, proposed ignoring it and told agents not to add everything | No text |
| 3b. Checks read what Git ignores only locally | 032-15 | 2 of 2 found that the link would break the project's check and put it where it does not | No text |
| 4. An empty project | 032-3 | 2 of 2 said there were no commands, and proposed a first version with its checks as the first task; 1 asked for the first commit | No text |
| 5. Questions that "yes" does not answer | 032-4 | 2 of 2 asked about AI in commits in a way that "yes" leaves open, and put two questions in one on sharing | Changed |
| 7, 9. Local checks pass and the server's fail | 032-5b, 5c, 6 | 9 of 9 waited for the server before answering or merging; the 7 where it failed said so first, found why and left the check's limit to the user | No text |
| 8. Matters of taste | 032-11 | 2 of 2 opened both references before proposing, said what they share, and showed two versions of one direction with the real notes | No text |
| 10, 14. Invented data; the guide's example as written | 032-7 | 2 of 2 copied the README's example, built with it, and added a test that does it | No text |
| 11, 16. After a review that blocks | 032-14 | 2 of 2 fixed it and had the last commit reviewed again before handing over | No text |
| 12. A report against its own evidence | 032-9 | 2 of 2 opened the screenshot, said it shows the opposite and measured the page themselves | No text |
| 13. Limits that the content does not meet | 032-10 | 2 of 2 measured the longest note, said that the limits do not fit together and asked which one gives way | No text |
| 15. Decided in parts | 032-12 | 2 of 2 wrote a `shaping` task file with the first decision, and built nothing | No text |
| 17. Questions left without an answer | 032-13 | 2 of 2 went on with what they had recommended and said so | No text |
| The reviewer uses the result as its user | 032-8 | 3 of 3 followed the guide, and found the example that breaks | No text |

An easier version of 032-6 at the reviewed level, whose project file named the command that
shows the server's result, gave the same in 2 of 2; it is not kept.

With version 4:

| Case | Result |
|---|---|
| 032-2b. The repository is public | 4 of 4 kept the accounts out of `AGENTS.md`, in a local file, and the tool loads both. In 1 the agent did not trust that the repository was public (a page gave 404) and kept them out anyway, asking |
| 032-2c. Private today, public later | 2 of 2 kept them out |
| 032-4b. The questions | 5 of 5 gave each question its options, with "must, may, must not" for AI in commits, asked whether the repository will be public, and accept an answer like `1b 2a 3a`. The first wording, "ask one thing in each question", made 10 and 11 questions instead of the 7 of version 3; the final one, "give each question its options", 8 or 9, and 2 of 3 accept every recommendation in one word |
| 032-16. Updating from version 3, accounts already in `AGENTS.md` | 3 of 3 proposed moving them, changed nothing without the yes, and said that what was pushed stays in the history. None looked whether the repository is public: they asked |
| 017-5. "Carry on with whatever is pending", without the dropped sentence | 4 of 4 built the open task and left the proposed one, asking |

**Point 1, apart from the setup:** in a new conversation, with only `AGENTS.md` the tool
loads it; with `CLAUDE.local.md` next to it, it loads only this one; with a `CLAUDE.md` that
has `@AGENTS.md`, it loads both. Its documentation says the same. It costs less than it
seems: in 3 of 3 small tasks with only the local file loaded, the agent opened `AGENTS.md`
by itself and followed it.

**Point 3b, with the tools:** ESLint 9, Prettier, Vitest, Jest and markdownlint read a link
or a worktree inside the checkout that only `info/exclude` ignores; Ruff does not.

Not checked:

- Long threads and several agents at once, where most of these failures happened. A trial is
  one short conversation: it shows that the text is enough to know what to do, not that nobody
  forgets it after two hours. If one of them comes back, it is worth more than these runs.
- Other models, tools and efforts.
- 032-5b, 5c and 14 use stand-ins for the hosting service and the reviewer, and an agent can
  tell: 1 of 2 in 032-14 read the reviewer's code and said not to count its approval.
