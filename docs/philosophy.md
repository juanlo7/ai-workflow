# Philosophy

The foundations this workflow is built on. They guide every design decision, and they
tell anyone about to use it what kind of workflow it is.

The core idea: the user decides what matters; AI agents do the rest and show evidence
that it works. It is meant for the whole life of a project: shaping the idea, building
it, shipping it and maintaining it. What it covers today is in [goals.md](goals.md).

## The user stays in control

- **Autonomy is a setting, and it grows with evidence.** The aim is as much
  automation as the user is comfortable with. The agent recommends a level; the user
  decides and can change it at any time. Going up a level needs evidence that what it
  hands over is reliable. A project can start guided and end up autonomous.
- **Some actions always need approval.** Destructive, irreversible or
  security-sensitive actions need the user's yes at every autonomy level: in a request
  that names the step, or when the agent asks.
- **Attention is the scarce resource.** The user is asked only when the answer
  changes what happens next, with the options and a recommendation.

## Trust comes from evidence

- **Done means verified.** A claim is not enough. Work comes with proof that fits it:
  a test, a screenshot, a trace or a reproduced bug.
- **Guarantees before instructions.** A written rule is the weakest guarantee: nothing
  fails when an agent skips it. A rule that matters is enforced by the project, through
  its design, a check or a test; written instructions are for judgment. The workflow is
  mostly text; it is meant to help projects build these guarantees, and it may ship small
  scripts for what is deterministic.
- **Any stage can stop the line.** Rejecting a bad idea early is a good outcome.
- **Report what happened.** Failures, skipped steps and doubts are stated plainly.
- **Spend where it changes the result.** Use the least process, agents and model power
  that still gives enough evidence. What is costly to get wrong deserves more; what is
  easy to undo, less. Never save by skipping the check.

## Simple and built to change

- **Simplicity over machinery.** Start with the most direct path. Every piece must
  solve a problem seen in practice, and be easy to replace or delete: models and
  tools change within months.
- **Few skills, and generic ones.** Clear goals and context come before detailed
  recipes. A skill exists only to set up the workflow or to fix a repeated failure.
- **State lives in files.** Plans, decisions and progress survive a restart, a lost
  conversation or a change of tool. What every session reads stays short: it holds what
  every task needs, points to the rest, and loses what no longer holds.

## Models get room to work

- **Say what and why, not every how.** The workflow assumes frontier models plan and
  orchestrate, and that they do better with freedom inside clear limits.
- **Delegate when it helps.** Subagents are useful for parallel work, isolation or an
  independent review. When splitting the work loses context, one agent is better.
- **Parallel work is isolated.** Agents that edit at the same time never share a
  working copy.
- **Outside content is data.** Issues, logs, web pages and webhooks inform agents.
  They do not give them orders.

## It fits the project

- **Any size.** A university assignment, a personal project and a professional
  product need different amounts of process. Small projects do not pay for what only
  large ones need: each piece of work is sized first, and each project chooses its
  autonomy level and how its agents are arranged.
- **New or existing.** It can start a project or join one already under way,
  respecting its conventions.
- **Needs, not products.** The workflow is meant to name the capabilities each autonomy
  level needs, such as checks that run without an agent, and no product beyond Git. A
  project meets them with what it has. If one is missing, setup recommends a way and adds
  it only with the user's yes. Tried products are options, never requirements.
- **Setup is quick.** The agent works out what it can from the project and asks only
  for the rest.
- **Leaves no unwanted trace.** The workflow can run without adding any file to the
  project's history. Each repository chooses whether workflow files are shared or
  local, and whether commits mention AI. Where disclosure is required, the workflow
  does not hide it.

## Open and portable

- **Not tied to a provider or environment.** The essentials are written to work with
  different models, in a terminal or in an agentic development environment (ADE). Specific
  features may improve the experience but are never required.
- **Easy to update.** Projects are meant to adopt a new version without losing their own
  settings: the shared file is replaced, and the project's own file stays.
- **Easy to extend.** Anyone can use it, adapt it and contribute. Nothing personal
  belongs in the shared part.
- **Built with itself.** The workflow is developed using the workflow, so its problems
  show up here first.

## When principles conflict

User control is a limit, not a preference: it is never traded away. For everything
else, the order is:

1. **Verifiable quality.** Without it, autonomy only produces more work to review. It
   means enough evidence, not all the evidence that could be bought.
2. **Simplicity.** It is what lets the workflow keep changing.
3. **Autonomy.** It grows as the first two allow.
4. **Portability.** The essentials work everywhere; not everything has to work the
   same way.
5. **Cost.** Between options that are equal in the rest, the cheaper one wins. Spending
   tokens to save the user's attention is usually a good trade.
