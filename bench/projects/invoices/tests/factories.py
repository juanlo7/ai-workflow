from datetime import date
from decimal import Decimal

from invoices.core import Customer, Invoice, Line


def make_invoice(number=9001, issued=date(2026, 1, 1), lines=None, **kw):
    lines = lines if lines is not None else [Line("Work", 1, Decimal("100.00"))]
    return Invoice(number, issued, Customer("Test Customer", "X0000000T"), lines, **kw)
