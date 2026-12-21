"""The invoice as plain text, as it is printed and sent to the customer."""

FOOTER = "Thank you."


def render(inv):
    out = [
        f"INVOICE {inv.number}",
        f"Date: {inv.issued.isoformat()}",
        f"To: {inv.customer.name} ({inv.customer.tax_id})",
        "",
    ]
    for line in inv.lines:
        amount = line.quantity * line.unit_price
        out.append(f"{line.description:<30} {line.quantity:>3} x {line.unit_price:>8.2f} = {amount:>9.2f}")
    out += [
        "",
        f"{'Net':<30} {inv.net:>26.2f}",
        f"{'VAT 21%':<30} {inv.vat:>26.2f}",
        f"{'Total':<30} {inv.total:>26.2f}",
        "",
        FOOTER,
    ]
    return "\n".join(out)
