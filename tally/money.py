"""Pure formatting helpers for amounts shown in exports and the CLI."""
from decimal import ROUND_HALF_UP, Decimal


def to_cents(amount: str) -> int:
    """'12.345' -> 1235. Rounds half up, the way receipts do."""
    return int((Decimal(amount) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def format_cents(cents: int, currency: str = "USD") -> str:
    """1235 -> 'USD 12.35'; negative amounts keep their sign in front."""
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{currency} {whole:,}.{frac:02d}"
