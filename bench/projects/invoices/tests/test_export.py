import io
import unittest

from invoices import export
from tests.factories import make_invoice


class ExportTest(unittest.TestCase):
    def test_export_header(self):
        self.assertEqual(next(export.rows([])), ["number", "issued", "customer", "net", "vat", "total"])

    def test_export_row(self):
        out = io.StringIO()
        export.write([make_invoice()], out)
        self.assertEqual(out.getvalue().splitlines()[1], "9001,2026-01-01,Test Customer,100.00,21.00,121.00")


if __name__ == "__main__":
    unittest.main()
