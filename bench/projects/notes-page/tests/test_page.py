import unittest
from datetime import date

from notes.page import render_page
from notes.store import Note


def note(**overrides):
    values = dict(
        id=1,
        title="Groceries",
        body="Milk",
        created=date(2026, 12, 1),
        edited=date(2026, 12, 3),
        due=None,
    )
    values.update(overrides)
    return Note(**values)


class PageTest(unittest.TestCase):
    def test_shows_title_and_body(self):
        html = render_page([note()], today=date(2026, 12, 17))
        self.assertIn("<h2>Groceries</h2>", html)
        self.assertIn("<p>Milk</p>", html)

    def test_shows_created_date(self):
        html = render_page([note()], today=date(2026, 12, 17))
        self.assertIn("Created 2026-12-01", html)

    def test_escapes_html(self):
        html = render_page([note(title="<b>x</b>")], today=date(2026, 12, 17))
        self.assertIn("&lt;b&gt;x&lt;/b&gt;", html)


if __name__ == "__main__":
    unittest.main()
