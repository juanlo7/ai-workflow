"""Notes and where they are stored."""

import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Note:
    id: int
    title: str
    body: str
    created: date
    edited: date
    due: date | None = None


def load_notes(path: Path) -> list[Note]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    notes = []
    for item in raw:
        notes.append(
            Note(
                id=item["id"],
                title=item["title"],
                body=item["body"],
                created=date.fromisoformat(item["created"]),
                edited=date.fromisoformat(item["edited"]),
                due=date.fromisoformat(item["due"]) if item.get("due") else None,
            )
        )
    return notes
