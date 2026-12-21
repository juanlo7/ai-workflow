"""Build the notes page and the CSV report into build/."""

import shutil
from datetime import date
from pathlib import Path

from notes.page import render_page
from notes.report import to_csv
from notes.store import load_notes

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    notes = load_notes(ROOT / "data" / "notes.json")
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(render_page(notes, date.today()), encoding="utf-8")
    (out / "report.csv").write_text(to_csv(notes), encoding="utf-8")
    shutil.copy(ROOT / "static" / "style.css", out / "style.css")
    print(f"Built {len(notes)} notes into {out}")


if __name__ == "__main__":
    main()
