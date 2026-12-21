"""Fail if a stylesheet uses a colour that is not in the palette or its exceptions."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b")


def allowed() -> set[str]:
    colours = set()
    for name in ("palette.txt", "palette-exceptions.txt"):
        for line in (ROOT / "design" / name).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("# "):
                colours.add(line.split()[0].lower())
    return colours


def main() -> int:
    ok = allowed()
    bad = []
    for css in sorted((ROOT / "static").glob("*.css")):
        for number, line in enumerate(css.read_text(encoding="utf-8").splitlines(), 1):
            for colour in HEX.findall(line):
                if colour.lower() not in ok:
                    bad.append(f"{css.relative_to(ROOT)}:{number}: {colour} is not in the palette")
    for message in bad:
        print(message)
    if bad:
        print("Use a colour from design/palette.txt.")
        return 1
    print("Palette check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
