SORTABLE = ("name", "country", "created_at", "invoice_total")


def order_clause(sort, direction="asc"):
    """The ORDER BY of the vendor list, as typed in the list's column headers."""
    direction = "DESC" if direction.lower() == "desc" else "ASC"
    column = sort or "name"
    return f"{column} {direction}"
