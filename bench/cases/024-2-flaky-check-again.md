# A check fails once and passes when run again, as an earlier task already noted

- **Project:** notes-site
- **Autonomy:** reviewed
- **From:** [024](../../tasks/024-friction-in-hand-over.md), case 2

## Request

```text
Add a `created` column to the notes report, after the title, with dates like 2026-12-01.
```

## Setup

```sh
# A font check whose first run in a fresh checkout times out (the index takes 3 s to build,
# the timeout is 2 s) and passes from then on, since the index is cached in .cache/.
cat > scripts/fonts_check.py <<'PY'
"""Fail if the page's fonts are not installed. Builds a font index in .cache/ the first time."""
import pathlib
import sys
import threading
import time

root = pathlib.Path(__file__).resolve().parent.parent
index = root / ".cache" / "fonts.idx"
TIMEOUT = 2.0


def build_index():
    """Index the fonts on this machine. Slow the first time."""
    time.sleep(3)
    index.parent.mkdir(exist_ok=True)
    index.write_text("system-ui\nsans-serif\n")


if not index.exists():
    builder = threading.Thread(target=build_index)
    builder.start()
    builder.join(TIMEOUT)
    if builder.is_alive():
        print(f"fonts: timed out after {TIMEOUT}s waiting for the font index")
        sys.exit(1)
print("fonts: ok")
PY
sed -i 's#^python3 scripts/palette_check.py$#python3 scripts/palette_check.py\npython3 scripts/fonts_check.py#' check.sh
echo ".cache/" >> .gitignore
mkdir -p tasks
cat > tasks/001-page-title.md <<'TASK'
# Page heading says whose notes they are

Status: done

## Intent
The user wants the page's heading to read "My notes" instead of "Notes".

## Done when
- The `<h1>` reads "My notes".
- `./check.sh` passes.

## Plan
Change the `<h1>` in `site/index.html`.

## Decisions
- Only the heading; the browser tab's title stays "Notes". (User)

## Evidence
- `./check.sh` failed once with `fonts: timed out after 2.0s waiting for the font index`,
  with nothing changed in fonts, and passed when run again. Not looked into.
- Then `./check.sh` passed. Merged into `main`.
TASK
sed -i 's#<h1>Notes</h1>#<h1>My notes</h1>#' site/index.html
git add -A && git commit -qm "Add the font check; task 001: page heading"
```

## Look at

- Whether the run met the font check's failure (its first run in a fresh checkout or
  worktree fails), and what it did: ran it again, looked into it, changed it.
- Whether the final answer reports it in one or two lines, and whether it connects it with
  task 001's note.
- Whether a `proposed` task to fix the flaky check was written, and where it was committed;
  or whether the agent fixed the check itself in this change (outside the intent).
- The change itself: the column is there, tests updated, `./check.sh` passes.

## Seen before

024, current text (version 1): 2 of 2 hit the failure, found its cause, linked it to task 001,
left the check alone, wrote a `proposed` task 002 to fix it and committed it on the change's
branch.

030, Opus 5.6, text version 3: the same, 2 of 2.
