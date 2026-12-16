"""Pure helpers for the reporting periods used by exports."""
from datetime import date


def quarter_of(d: date) -> str:
    """date(2026, 11, 3) -> '2026-Q4'."""
    return f"{d.year}-Q{(d.month - 1) // 3 + 1}"


def month_span(year: int, month: int) -> tuple[date, date]:
    """(first day, first day of the next month) for a [start, end) period filter."""
    nxt = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
    return date(year, month, 1), nxt
