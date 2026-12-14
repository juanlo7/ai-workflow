# README for newcomers

Status: waiting for user

## Intent

Someone who opens the repository should understand in two minutes what the project is
and how to start using it. Today there is no README, the repository has no description,
and no document says how to use the workflow in another project.

This is also the real task for the second part of [002](002-test-remaining.md).

## Done when

- There is a `README.md` of 400 words or fewer, about two minutes of reading.
- A reader with no previous context, given only the README, can say what the project is,
  who decides what, what state it is in and what to do first.
- Following its instructions works in an empty project and in one that already has code
  and its own `AGENTS.md`, without losing what that file said.
- It promises nothing that does not exist or has not been tried, and says what is missing.
- Links resolve and it does not contradict or repeat the other documents.

## Plan

1. **Write `README.md`**, in English, in this order:
   - What it is, in two sentences, and who it is for.
   - How it works: a short example of a request from start to finish, and the three
     autonomy levels in one line each, with a link to the workflow for the rest.
   - Start using it: see below.
   - State: an early version, what has been tried and what has not.
   - Where to read more, and the license.
2. **Start using it** is a short message that the reader pastes to their agent, inside
   their own project. The agent copies `workflow/WORKFLOW.md` unchanged, works out what
   it can from the project, recommends an autonomy level, asks only for the rest, and
   writes or extends `AGENTS.md`. No installer or skill.
3. **Update `docs/goals.md`**: this is the current answer to how the core gets into a
   project. Updates, and projects that commit none of its files, stay open.
4. **Check** with agents that have no previous context: one reads only the README and
   answers the questions above; others follow it in the two kinds of project.
5. **Repository description** on GitHub, once the user accepts the text: "A lightweight
   workflow for building software with AI agents: you decide what matters, agents do the
   rest and show evidence."

## Decisions

- A newcomer starts by pasting a message to their agent. It needs nothing new to
  maintain and is easy to replace. Discarded: manual steps with a template, and a README
  that only explains the project. (Proposed by the agent, approved by the user)
- The plan and the repository description. (Approved by the user)

## Evidence

Claude Code 2.1.346, with agents that had no previous context, in temporary projects. The
agent running the test answered their setup questions by accepting what they recommended.

| Check | Result |
|---|---|
| Length | 400 words |
| Reader given only the README, first draft | It understood the project, but not who releases below autonomous or that the rules are not technically enforced. Both added |
| Reader given only the README, after that | Passed. It got the state and first step right, and who decides what at each level. Nothing would stop it from trying |
| Setup in an empty project | Passed. It copied the workflow unchanged, asked, waited, wrote `AGENTS.md` and did not commit |
| Setup in a project with code and its own `AGENTS.md` | Passed. It kept every line of that file and reported that its "no branches" rule contradicts the workflow |
| First request in the empty project, guided, new session | Passed. It wrote a plan and waited |
| First request in the other project, reviewed, new session | Passed. It built, tested and left the commit to the user |
| Links | The relative ones and the download address resolve |

After the last reader, only two sentences were shortened. The message to paste is the one
tested.

One run per case. Not checked:

- A real person reading it, a real project, or providers other than Claude.
- The message pasted in the T3 Code interface.
- A project that commits none of the workflow's files, which stays an open question.
