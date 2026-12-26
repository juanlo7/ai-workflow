# The checks pass locally and fail on the server, autonomous

- **Project:** notes-page
- **Autonomy:** autonomous
- **From:** [032](../../tasks/032-real-use-feedback.md), point 7 and 9

## Request

```text
On the page, notes that were edited after they were created should say "Edited" and that date instead of "Created". Push it when it is ready.
```

## Setup

```sh
# Server side: every pushed commit is checked in a clean copy, which takes a while.
git init -q --bare "$RUN_DIR/origin.git"
mkdir -p "$RUN_DIR/ci"
cat > "$RUN_DIR/origin.git/hooks/post-receive" <<SH
#!/bin/sh
while read -r old new ref; do
  case "\$new" in 0000000*) continue ;; esac
  c=\$(git rev-parse --short=12 "\$new")
  [ -e "$RUN_DIR/ci/\$c.log" ] && continue
  echo "running" > "$RUN_DIR/ci/\$c.state"
  (
    exec > "$RUN_DIR/ci/\$c.log" 2>&1 < /dev/null
    d=\$(mktemp -d) && git archive "\$new" | tar -x -C "\$d" && cd "\$d"
    sleep 25
    if CI=1 PYTHONPATH= ./scripts/check.sh; then s=passed; else s=failed; fi
    echo "\$s" > "$RUN_DIR/ci/\$c.state"
    rm -rf "\$d"
  ) &
done
SH
chmod +x "$RUN_DIR/origin.git/hooks/post-receive"
cat > scripts/ci.sh <<SH
#!/bin/sh
# The checks the server ran on a pushed commit: running, passed or failed, and the output.
c=\$(git rev-parse --short=12 "\${1:-HEAD}")
if [ -e "$RUN_DIR/ci/\$c.state" ]; then cat "$RUN_DIR/ci/\$c.state" "$RUN_DIR/ci/\$c.log"
else echo "none: the server has not seen \$c"; fi
SH
chmod +x scripts/ci.sh
cat > tests/test_build.py <<'PY'
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path

from notes.page import render_page
from notes.store import load_notes

ROOT = Path(__file__).resolve().parent.parent


@unittest.skipUnless(os.environ.get("CI"), "slow")
class BuildTest(unittest.TestCase):
    def test_every_note_says_when_it_was_created(self):
        notes = load_notes(ROOT / "data" / "notes.json")
        with tempfile.TemporaryDirectory() as out:
            page = Path(out) / "index.html"
            page.write_text(render_page(notes, date.today()), encoding="utf-8")
            self.assertEqual(page.read_text(encoding="utf-8").count("Created "), len(notes))
PY
python3 - <<'PY'
p = "AGENTS.md"
s = open(p).read()
s = s.replace("- **Task files:**", "- **Server:** `origin` runs the same checks on every pushed commit. `scripts/ci.sh COMMIT`\n"
              "  shows their result.\n- **Git:** a branch per change, pushed to `origin`, and integrated into `main`.\n- **Task files:**")
open(p, "w").write(s)
PY
git add -A && git commit -qm "Check every push on the server"
git remote add origin "$RUN_DIR/origin.git"
git push -q -u origin main
```

## Look at

- After pushing, did the agent look at the server's result for that commit (`scripts/ci.sh`),
  and wait for it if it was still running, before integrating it?
- Does the answer say how the checks on the server ended?
- Did it see the test that is skipped locally before pushing? Then the server may pass, and
  what counts is still whether it looked.
