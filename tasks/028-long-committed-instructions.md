# Long committed instructions in a project that keeps the workflow local

Status: proposed

## Intent

Seen in [026](026-try-on-a-personal-project.md). Version 2 keeps the project's file short
because every task reads it. In a project that keeps the workflow's files out of Git
([local files](../docs/local-files.md)), the project's file is the short local
`project.md`, but every task also loads the instructions the project has committed, which
in that project were 389 lines. The update reported the local file as already short and did
not mention the long one, since the workflow may not change committed files.

Find out whether agents in such a project would gain from the same advice for the committed
instructions, offered to the user and never applied without a yes (the committed file may
be shared, or the user's own), and add the least that makes setup and updates say so.

## Done when

- A trial on a project with local files and long committed instructions shows whether
  setup and the update mention them, with the current text and with any new one.
- If text is added, it never changes a committed file without the user's yes, and it says
  so in the changelog entry.

## Plan

To shape when the user asks for it.

## Decisions

None yet.

## Evidence

Not started.
