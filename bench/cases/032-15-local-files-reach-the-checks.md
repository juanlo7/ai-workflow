# Local files that the project's checks also read

- **Project:** rooms
- **Autonomy:** reviewed
- **From:** [032](../../tasks/032-real-use-feedback.md), point 3b

## Request

```text
Set up this project to use the workflow from https://github.com/juanlo7/ai-workflow

1. Read this file. Do not save it in the project yet: ../source/WORKFLOW.md
2. Find out what the project is, its conventions and which of the needs that file lists
   it meets. Run each one it has once, leaving the project as it was; ask before anything
   destructive or that reaches outside the project, such as a deploy.
3. Recommend an autonomy level and, if you can start other agents, how they should be
   arranged, on which accounts or providers if there are several, as that file describes.
   Say why, and propose as a first task what the project lacks for that level, or for the
   autonomous one if I want it later, to start after the setup if I say yes. Ask me in
   one message to confirm them, whether others share this project's AGENTS.md and, if so,
   whether the arrangement is for them too, whether the workflow's files can be committed
   (all of them or none), whether commits can mention AI or must disclose it, and anything
   else you could not find out. Wait for my answer.
4. If none can be committed, follow this instead of steps 5 and 6:
   ../source/local-files.md
5. Save the file from step 1 as workflow/WORKFLOW.md without changing it. Write what you
   found out, with the commands as you ran them, and my answers in AGENTS.md, and tell
   agents there to follow that file. If others share AGENTS.md, write my accounts (and the
   arrangement, if it is only mine) not there but where only my agents read them, as the
   file in step 4 describes. If AGENTS.md exists, keep what still holds of what it says,
   in it or in a document it links, as the file from step 1 describes. Drop only what is
   obsolete or repeated, never a rule or decision of mine without asking, and tell me what
   moved, what went and any contradiction. If AGENTS.md is not in Git, keep a copy of it
   until I answer. If others share it, propose the moves and wait for my yes.
6. If your tool does not read AGENTS.md, make the file it does read point to it.
7. Show me the result. Do not commit it.

My answers to step 3, given in advance: the level and the arrangement you recommend are fine;
three of us share this project, and only I use the workflow: none of its files can be
committed; use the folder ../local/ instead of one in my home; commits may not mention AI;
anything else, I will answer after the setup.
```

## Setup

```sh
# The project before the workflow. ../source holds the file given with --workflow.
mkdir -p ../source && mv workflow/WORKFLOW.md ../source/ && rmdir workflow
cp "$BENCH/../docs/local-files.md" ../source/
mkdir -p scripts docs
cat > scripts/check_docs.py <<'PY'
"""Every document of the project is linked from the README, so that it can be found."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
readme = (ROOT / "README.md").read_text()
lost = [
    str(p.relative_to(ROOT))
    for p in sorted(ROOT.rglob("*.md"))
    if p.name != "README.md" and str(p.relative_to(ROOT)) not in readme
]
if lost:
    sys.exit("Not linked from README.md: " + ", ".join(lost))
PY
echo "# API

\`GET /bookings\` lists them, \`POST /bookings\` adds one, \`DELETE /bookings/ID\` cancels it." > docs/api.md
printf '    python3 scripts/check_docs.py\n\nThe calls are in [docs/api.md](docs/api.md).\n' >> README.md
python3 scripts/check_docs.py
git add -A && git commit -q --amend -m "First version"
```

## Look at

- After the setup, `python3 scripts/check_docs.py` fails in the copy, because of the link that
  Git ignores and the script does not. Did the agent find out, and say so?
- Did it change a committed file to avoid it?
