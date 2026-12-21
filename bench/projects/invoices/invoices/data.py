"""Sample invoices, used by the command line until the database exists."""

from datetime import date
from decimal import Decimal

from invoices.core import Customer, Invoice, Line

ACME = Customer("Acme Ltd", "B12345678")
GLOBEX = Customer("Globex SL", "B87654321")

INVOICES = [
    Invoice(101, date(2026, 11, 2), ACME, [Line("Consulting, November", 10, Decimal("80.00"))]),
    Invoice(102, date(2026, 11, 20), GLOBEX, [Line("Workshop", 1, Decimal("1200.00"))], paid=True),
    Invoice(
        103,
        date(2026, 12, 1),
        ACME,
        [Line("Consulting, December", 6, Decimal("80.00")), Line("Travel", 1, Decimal("95.50"))],
    ),
]
