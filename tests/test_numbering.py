from datetime import date

from tally.invoices.numbering import next_number


def test_first_number_of_the_year():
    assert next_number(None, date(2026, 1, 3)) == "INV-2026-0001"


def test_numbers_continue_within_a_year():
    assert next_number("INV-2026-0041", date(2026, 7, 1)) == "INV-2026-0042"


def test_numbers_restart_each_year():
    assert next_number("INV-2025-0310", date(2026, 1, 1)) == "INV-2026-0001"
