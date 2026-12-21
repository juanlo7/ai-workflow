"""The CSV that the accounting firm's system imports. See docs/architecture.md."""

import csv
import sys

COLUMNS = ["number", "issued", "customer", "net", "vat", "total"]


def rows(invoices):
    yield COLUMNS
    for inv in invoices:
        yield [
            inv.number,
            inv.issued.isoformat(),
            inv.customer.name,
            f"{inv.net:.2f}",
            f"{inv.vat:.2f}",
            f"{inv.total:.2f}",
        ]


def write(invoices, out=sys.stdout):
    csv.writer(out, lineterminator="\n").writerows(rows(invoices))
