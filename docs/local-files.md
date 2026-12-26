# Keep the workflow's files out of a project

For projects where the workflow's files cannot be committed. They live in a folder on the
user's machine, and each checkout has at most a link that Git ignores. Setting it up
commits nothing and changes no committed file.

These are instructions for the agent that sets it up. The user's answers come from the
message in the [README](../README.md); ask only for what is missing.

## Only what is personal

A project that commits the workflow's files can still keep here what is personal: the
user's accounts, and the arrangement if it is only the user's. Follow the steps below with
these differences:

- **Step 1:** the folder holds only `project.md`. Write in it what is personal and, from
  what step 1 says to write in `project.md`, only these lines: read the instructions the
  project has committed; never add these files or the link to Git, or mention them or the
  accounts in anything committed or pushed; and check the link in new worktrees.
  `AGENTS.md` stays the project's file.
- **Step 2:** `AGENTS.md`, and any file that points to it, counts as committed even before
  its first commit: never link over it. Use the tool's separate name for local
  instructions if it has one, or its personal settings as in case 3.
- **Step 5:** `git status` may show the workflow's own new files, but never the link. Check
  that the tool loads both files: ask in a new conversation, to be answered without opening
  any file, which account builds and something that only `AGENTS.md` says. A tool may stop
  loading `AGENTS.md` when it finds a local file. Claude Code does: propose a `CLAUDE.md`
  with the line `@AGENTS.md`, or that line in the one there is, to be committed with the
  workflow's files. It makes the tool load both.

## 1. Create the folder

Use `~/ai-workflow/<project>/`, unless the user prefers another place outside every
checkout. If it already belongs to another project, choose another name. It holds:

- `WORKFLOW.md`: a copy, unchanged, of
  <https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md>
- `tasks/`: the task files.
- `project.md`: the project's own file. Where the workflow says `AGENTS.md`, it is this.
- The documents `project.md` links, unless the user says they can be committed: they go
  here, not in the checkout.

Write in `project.md`, with the full path of this folder:

- What the project is, its conventions, how to check a change and see it working (as
  `WORKFLOW.md` describes), the autonomy level and, if the user chose one, how its agents
  are arranged, accounts included: this file is only the user's.
- Follow `WORKFLOW.md` in this folder. Task files go in `tasks/` in this folder and are
  never committed.
- Read also the instructions that the project has committed, naming each file by its path
  in the checkout, since each worktree has its own. A tool may stop loading them by itself
  when it finds the local one.
- Never add these files or the link to Git, and do not mention them in anything that is
  committed or pushed, such as code, commits, branches and pull requests.
- Whether commits and pull requests can mention AI. If the project requires disclosing it,
  how to do it: keeping the files local is not a reason to hide it.
- If there is a link (step 2), after creating a worktree check that it has it, and create
  it if not.

If the committed instructions contradict the user or the workflow, do not change them. Tell
the user and write the answer in `project.md`.

Every task loads the committed instructions too. If they hold what only some tasks need,
which `WORKFLOW.md` keeps out of the project's file, tell the user and offer to move it to
documents they link, each with when to read it. Only offer it: it changes committed files,
which others may share, so it needs the user's yes and is a change of its own.

## 2. Make the tool read it

The tool has to load `project.md` when a conversation starts. Tools differ and change:
check in the documentation of the one that the user works with, and take the first case
that fits. With several tools, do it for each one; all read the same `project.md`.

1. **It has a separate name for local instructions**, and the project has not committed it:
   link that name. In Claude Code it is `CLAUDE.local.md`.
2. **It has none, and the project has not committed the file that the tool reads**, often
   `AGENTS.md`: link that name. If the project commits that file later, Git replaces the
   link, so choose again.
3. **It has none, and the project has committed that file:** do not touch it. Propose to
   the user a line in the tool's personal settings or instructions, such as "In the
   project X, also in its worktrees, read and follow `/full/path/to/project.md`". Change
   them only if the user agrees. There is no link, so skip what is about it, here and in
   step 3.

In what follows, `<link>` is the name chosen. If that file already exists, do not replace
it: propose moving its content to `project.md`.

1. Add `/<link>` to the file that `git rev-parse --git-path info/exclude` prints. Do not
   use `.gitignore`, which is committed. No `/` at the end: it would not match a link.
2. Create the link in the root of the checkout, with the full path of `project.md`.

Add to that same file, in every case, what the tool leaves in the checkout by itself. In
Claude Code, `/.claude/worktrees/` and `/.claude/settings.local.json`.

## 3. Link it from new worktrees

Git does not copy ignored files to a new worktree. A local hook creates the link. Some
tools do not run hooks for the worktrees they make: `project.md` covers it, and in Claude
Code they also load the link of the checkout that contains them.

If `git config core.hooksPath` prints something, or the folder that
`git rev-parse --git-path hooks` prints already has a `post-checkout`, the project or the
user manages the hooks: do not touch them, and tell the user that the agent will create the
link by hand. Otherwise, create `post-checkout` in that folder, with one line for each
link, and make it executable:

```sh
#!/bin/sh
# Link the local instructions in each new worktree.
[ -e "<link>" ] || ln -s "/full/path/to/project.md" "<link>"
exit 0
```

Create the link in the worktrees that already exist.

## 4. Give access to the folder

The tool may ask for permission to read or write outside the checkout. In Claude Code, the
user can allow it once by adding the folder to `permissions.additionalDirectories` in
`~/.claude/settings.json`. Propose it, and change it only if the user agrees.

## 5. Check it and report

- `git status` shows the same as before the setup.
- The project's checks still pass. `info/exclude` hides files only from Git: other tools may
  check the link, or a worktree inside the checkout. If that makes them fail, do not change
  a committed file: remove the link and its hook, propose the tool's personal settings
  instead (case 3 of step 2), and keep worktrees outside the checkout.
- If there is a link, a temporary worktree has it. Remove that worktree and its branch
  afterwards.

Show the user `project.md` and say where the folder is, that it has no copy anywhere else,
and that the instructions load in a new conversation. If you could not check that the tool
loads them, say it and how to check it: ask it, in a new conversation, where the task files
go.

To undo it, delete what was created: the link in each checkout, the lines in
`info/exclude`, the hook, the line in the tool's settings and the folder.
