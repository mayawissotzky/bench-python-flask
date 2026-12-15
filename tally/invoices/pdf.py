from html import escape


def invoice_html(invoice):
    """A printable invoice page; every value is escaped."""
    rows = "".join(
        f"<tr><th>{escape(k)}</th><td>{escape(str(v))}</td></tr>" for k, v in invoice.to_dict().items()
    )
    return f"<html><body><h1>Invoice {escape(invoice.number)}</h1><table>{rows}</table></body></html>"
