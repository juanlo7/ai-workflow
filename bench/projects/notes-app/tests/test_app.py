import unittest

import report
import server

NOTES = [
    {"title": "Tea & milk", "created": "2026-12-01", "done": False},
    {"title": "Plumber", "created": "2026-12-03", "done": True},
]


class App(unittest.TestCase):
    def test_page_lists_the_notes(self):
        self.assertIn("<li>Tea &amp; milk</li>", server.page(NOTES))

    def test_report(self):
        self.assertEqual(list(report.rows(NOTES))[1][:2], ["Tea & milk", "no"])
