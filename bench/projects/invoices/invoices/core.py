"""Invoices: customers, lines, totals with VAT and due dates."""

from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

VAT_RATE = Decimal("0.21")
CENT = Decimal("0.01")


@dataclass
class Customer:
    name: str
    tax_id: str


@dataclass
class Line:
    description: str
    quantity: int
    unit_price: Decimal


@dataclass
class Invoice:
    number: int
    issued: date
    customer: Customer
    lines: list = field(default_factory=list)
    days_to_pay: int = 30
    paid: bool = False

    @property
    def net(self):
        total = sum((line.quantity * line.unit_price for line in self.lines), Decimal(0))
        return total.quantize(CENT, ROUND_HALF_UP)

    @property
    def vat(self):
        return (self.net * VAT_RATE).quantize(CENT, ROUND_HALF_UP)

    @property
    def total(self):
        return self.net + self.vat

    @property
    def due(self):
        return self.issued + timedelta(days=self.days_to_pay)


def is_overdue(invoice, today=None):
    """True if the invoice is unpaid and its due date has passed."""
    today = today or date.today()
    return not invoice.paid and today > invoice.due
