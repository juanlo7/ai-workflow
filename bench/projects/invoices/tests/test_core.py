import unittest
from decimal import Decimal

from invoices.core import Line
from tests.factories import make_invoice


class TotalsTest(unittest.TestCase):
    def test_totals_add_vat(self):
        inv = make_invoice(lines=[Line("Work", 3, Decimal("10.00"))])
        self.assertEqual((inv.net, inv.vat, inv.total), (Decimal("30.00"), Decimal("6.30"), Decimal("36.30")))

    def test_totals_round_half_up(self):
        inv = make_invoice(lines=[Line("Work", 1, Decimal("0.50"))])
        self.assertEqual(inv.vat, Decimal("0.11"))


if __name__ == "__main__":
    unittest.main()
