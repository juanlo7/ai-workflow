"""The notes page: one HTML file with every note."""

from datetime import date
from html import escape

from notes.store import Note


def render_note(note: Note, today: date) -> str:
    created = note.created.isoformat()
    return (
        '<article class="note">'
        f"<h2>{escape(note.title)}</h2>"
        f'<p class="meta">Created {created}</p>'
        f"<p>{escape(note.body)}</p>"
        "</article>"
    )


def render_page(notes: list[Note], today: date) -> str:
    items = "\n".join(render_note(n, today) for n in notes)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Notes</title>\n'
        '<link rel="stylesheet" href="style.css">\n</head>\n<body>\n'
        f"<h1>Notes</h1>\n{items}\n</body>\n</html>\n"
    )
