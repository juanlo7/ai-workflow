# Try real maintenance on a personal project

Status: done

## Intent

With all tasks done, the user asked to try the workflow on their personal web project,
supervised by the agent they talk to and following its recommendations. It is the project of
[026](026-try-on-a-personal-project.md); this public repository does not name it. The
question is what to do next here: whether real work shows a gap in the text, and whether
Maintain is worth building for other projects.

## Done when

- One real task in that project goes from request to integrated change at the autonomous
  level, and its result is checked by an agent that did not build it.
- What got in the way is written here, each point with a change or the reason for none.
- There is a recommendation on Maintain for other projects, based on what that project needs.

## Plan

Look for what the project needs today, give it to an agent as the user would ask for it, and
check the result apart from its report. Report only: `workflow/` does not change here.

## Decisions

- **Real maintenance, not a copy of our Maintain loop.** The project's list of pending
  improvements was already done. Its CI and deployments had no failure in the 65 runs since
  September, so a loop that waits for a failed check would have had nothing to do. What it
  did have was known vulnerabilities in its development tools, which nothing had pointed
  out: its checks do not look for them and the host's alerts were off. (Agent)
- **Recommendation: do not extend the Maintain loop to other projects yet.** The one real
  need seen is not a failed check but something that goes bad with time while every check
  stays green: the "date" source of [018](018-maintain-design.md). For dependencies a
  notice from the host is enough, with no agent and no cost until there is something to fix;
  the fix is then a normal task. Turning it on is the user's decision. Build more when a
  second need appears that no such notice covers. (Agent)
- **No change to `workflow/`.** The points below are one case each, and the agent resolved
  all of them well. (Agent)

## Evidence

**The task, 2026-12-21.** Claude Opus 5.6, in a worktree of its own from the integration
branch, about 14 minutes. The brief gave the request, the level and which checkout not to
touch. It wrote the task file, updated only the lock file, had it reviewed by Claude Sonnet
5.6, opened the pull request, merged it once CI passed and checked the deployed preview.

- It compared the built site before and after, byte for byte, as proof that nothing changed.
- The review noted that some new versions were hours old. It went back to releases at least
  a week old, and had the new commit reviewed again without being told to.
- It left the release to the user, as the project's file says.
- It said what it had not checked, and that its full browser pass was on the first commit.

**Checked apart from its report:** the merged pull request changes one file, CI passed on the
merged commit, a new audit of the integration branch finds nothing, the deployment succeeded,
the user's checkout and its uncommitted work are as they were, and no server was left running.

**What got in the way:**

- *Is fixing a vulnerability "security-sensitive"?* The text leaves those actions to the user
  and does not say. The agent took the request as the approval, and wrote a task file. No
  change: here the user had asked. To watch in work that starts without the user.
- *Does a commit changed after the review need another?* The text does not say. The agent
  asked for one. No change.
- *The committed instructions and the local file disagree* on whether agents may commit. The
  agent followed the local one. It is the project's, for the user to settle.
- *The branch and worktree stayed* after merging; the agent said so and this thread removed
  the worktree and the local branch.
- *The project's file does not give the Node version CI uses,* and the machine has another.
  The project's to add.

**Not checked:**

- A clean session: the agent was started from this repository's thread, so its instructions
  loaded too, though it was told they did not apply. The brief also repeated some of the
  project's rules, so this does not show that the text alone is enough for those.
- One task, on one small project. A release, and work that starts without the user.
