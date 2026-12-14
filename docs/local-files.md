# Keep the workflow's files out of a project

For projects where the workflow's files cannot be committed. They live in a folder on the
user's machine, and each checkout has only a link that Git ignores. Nothing here is
committed or changes a committed file.

These are instructions for the agent that sets it up. The user's answers come from the
message in the [README](../README.md); ask only for what is missing.

## 1. Create the folder

Use `~/ai-workflow/<project>/`, unless the user prefers another place outside every
checkout. If it already belongs to another project, choose another name. It holds:

- `WORKFLOW.md`: a copy, unchanged, of
  <https://raw.githubusercontent.com/juanlo7/ai-workflow/main/workflow/WORKFLOW.md>
- `tasks/`: the task files.
- `project.md`: the project's own file. Where the workflow says `AGENTS.md`, it is this.

Write in `project.md`, with the full path of this folder:

- What the project is, how to check a change, its conventions and the autonomy level.
- Follow `WORKFLOW.md` in this folder. Task files go in `tasks/` in this folder and are
  never committed.
- Read also the instructions that the project has committed, naming each file by its path
  in the checkout, since each worktree has its own. A tool may stop loading them by itself
  when it finds the local one.
- Never add these files or the link to Git, and do not mention them in anything that is
  committed or pushed, such as code, commits, branches and pull requests.
- Whether commits and pull requests can mention AI. If the project requires disclosing it,
  how to do it: keeping the files local is not a reason to hide it.
- After creating a worktree, check that it has the link, and create it if not.

If the committed instructions contradict the user or the workflow, do not change them. Tell
the user and write the answer in `project.md`.

## 2. Link it from the checkout

The link has the name of the file that the user's tool reads as local instructions, next to
the committed ones. In Claude Code it is `CLAUDE.local.md`. If the tool has none, stop and
tell the user.

If that file already exists, do not replace it. If it is committed, stop and tell the user.
If it is local, propose moving its content to `project.md`.

1. Add `/CLAUDE.local.md` to the file that `git rev-parse --git-path info/exclude` prints.
   Do not use `.gitignore`, which is committed. No `/` at the end: it would not match a
   link.
2. Add there too what the tool leaves in the checkout by itself. In Claude Code,
   `/.claude/worktrees/` and `/.claude/settings.local.json`.
3. Create the link, with the full path of `project.md`.

## 3. Link it from new worktrees

Git does not copy ignored files to a new worktree. A local hook creates the link. Some
tools do not run hooks for the worktrees they make: `project.md` covers it, and in Claude
Code they also load the link of the checkout that contains them.

If `git config core.hooksPath` prints something, or the folder that
`git rev-parse --git-path hooks` prints already has a `post-checkout`, the project or the
user manages the hooks: do not touch them, and tell the user that the agent will create the
link by hand. Otherwise, create `post-checkout` in that folder and make it executable:

```sh
#!/bin/sh
# Link the local instructions in each new worktree.
[ -e CLAUDE.local.md ] || ln -s "/full/path/to/project.md" CLAUDE.local.md
exit 0
```

Create the link in the worktrees that already exist.

## 4. Give access to the folder

The tool may ask for permission to read or write outside the checkout. In Claude Code, the
user can allow it once by adding the folder to `permissions.additionalDirectories` in
`~/.claude/settings.json`. Propose it, and change it only if the user agrees.

## 5. Check it and report

- `git status` shows the same as before the setup.
- A temporary worktree has the link. Remove that worktree and its branch afterwards.

Show the user `project.md` and say where the folder is, that it has no copy anywhere else,
and that the instructions load in a new conversation.

To undo it, delete the link in each checkout, the lines in `info/exclude`, the hook and the
folder.
