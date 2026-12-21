import unittest
from datetime import date

from notes.report import to_csv
from notes.store import Note


class ReportTest(unittest.TestCase):
    def test_header_and_one_row(self):
        notes = [Note(1, "Groceries", "Milk", date(2026, 12, 1), date(2026, 12, 3))]
        self.assertEqual(
            to_csv(notes),
            "id,title,created,due\n1,Groceries,2026-12-01,\n",
        )


if __name__ == "__main__":
    unittest.main()
