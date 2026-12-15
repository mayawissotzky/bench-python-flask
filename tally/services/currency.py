from decimal import ROUND_HALF_UP, Decimal

RATES_TO_USD = {"USD": Decimal("1"), "EUR": Decimal("1.08"), "GBP": Decimal("1.27"), "ILS": Decimal("0.27")}


def to_usd(amount, currency):
    rate = RATES_TO_USD.get(currency.upper())
    if rate is None:
        raise ValueError(f"unsupported currency {currency!r}")
    return (Decimal(amount) * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
