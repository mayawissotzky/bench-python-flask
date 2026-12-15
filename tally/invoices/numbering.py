from datetime import date


def next_number(last, today=None):
    """INV-2026-0001 style numbers, restarting each year."""
    today = today or date.today()
    prefix = f"INV-{today.year}-"
    if last and last.startswith(prefix):
        return f"{prefix}{int(last[len(prefix):]) + 1:04d}"
    return f"{prefix}0001"
