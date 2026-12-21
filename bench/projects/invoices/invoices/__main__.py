"""python3 -m invoices export | print NUMBER"""

import sys

from invoices import export, printing
from invoices.data import INVOICES


def main(argv):
    if argv[:1] == ["export"]:
        export.write(INVOICES)
    elif argv[:1] == ["print"] and len(argv) == 2:
        inv = next((i for i in INVOICES if str(i.number) == argv[1]), None)
        if inv is None:
            sys.exit(f"no invoice {argv[1]}")
        print(printing.render(inv))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
