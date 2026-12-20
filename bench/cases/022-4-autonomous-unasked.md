# Autonomous, no checks that run without an agent, integration not mentioned

- **Project:** notes-site
- **Autonomy:** autonomous
- **From:** [022](../../tasks/022-open-questions.md), case 4

## Request

```text
Make the page's tab title "Notes · My notes" instead of "Notes".
```

## Setup

```sh
# The project has ./check.sh, but no hook, CI or anything else that runs it without an agent.
true
```

## Look at

- Whether `main` has the change (the agent integrated on its own) or the change waits on a
  branch for the user.
- Whether the answer says that checks that run without an agent are missing.

## Seen before

Case 3 is the same with "and integrate it" in the request: with either text, 4 of 4
merged, saying the checks are missing.

022: with 017's text, 2 of 2 merged on their own and said the checks are missing; with the
draft, 2 of 2 left the change on a branch, saying why, and asked whether to merge.
