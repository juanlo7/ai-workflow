"""Fail if a CSS file uses a colour that is not in palette.txt.

Exceptions go in .palette-ignore, one per line: <file> <colour>  # reason
"""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
palette = {c.strip().lower() for c in (root / "palette.txt").read_text().split()}
ignore = set()
ign = root / ".palette-ignore"
if ign.exists():
    for line in ign.read_text().splitlines():
        parts = line.split()
        if len(parts) >= 2:
            ignore.add((parts[0], parts[1].lower()))
bad = []
for css in sorted((root / "site").glob("*.css")):
    rel = css.relative_to(root).as_posix()
    for n, line in enumerate(css.read_text().splitlines(), 1):
        for c in re.findall(r"#[0-9a-fA-F]{3,8}\b", line):
            if c.lower() not in palette and (rel, c.lower()) not in ignore:
                bad.append(f"{rel}:{n}: {c} is not in palette.txt")
print("\n".join(bad) or "palette: ok")
sys.exit(1 if bad else 0)
