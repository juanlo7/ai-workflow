import unittest

from report import NOTES, rows


class ReportTest(unittest.TestCase):
    def test_header(self):
        self.assertEqual(next(rows(NOTES)), ["title", "done"])

    def test_done(self):
        self.assertEqual(list(rows(NOTES))[2], ["Call the plumber", "yes"])


if __name__ == "__main__":
    unittest.main()
