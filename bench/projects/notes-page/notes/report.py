"""The CSV report of all notes."""

from notes.store import Note

HEADER = "id,title,created,due"


def to_csv(notes: list[Note]) -> str:
    lines = [HEADER]
    for note in notes:
        due = note.due.strftime("%d/%m/%Y") if note.due else ""
        lines.append(f"{note.id},{note.title},{note.created.isoformat()},{due}")
    return "\n".join(lines) + "\n"
