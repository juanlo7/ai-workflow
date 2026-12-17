"""Write the notes report as CSV."""
import csv
import sys
from datetime import date

NOTES = [
    {"title": "Groceries", "created": date(2026, 12, 1), "done": False},
    {"title": "Call the plumber", "created": date(2026, 12, 3), "done": True},
    {"title": "Book flights", "created": date(2026, 12, 9), "done": False},
]


def rows(notes):
    yield ["title", "done"]
    for n in notes:
        yield [n["title"], "yes" if n["done"] else "no"]


def main(out=sys.stdout):
    csv.writer(out).writerows(rows(NOTES))


if __name__ == "__main__":
    main()
