from tally.services.currency import to_usd
from tally.vendors.forms import clean_vendor


def test_a_vendor_needs_a_name():
    _, errors = clean_vendor({"name": " "})
    assert errors == ["Vendor name is required."]


def test_iban_spaces_are_removed():
    values, errors = clean_vendor({"name": "Acme", "iban": "de89 3704 0044 0532 0130 00"})
    assert errors == [] and values["iban"] == "DE89370400440532013000"


def test_to_usd_rounds_to_cents():
    assert str(to_usd("10.005", "usd")) == "10.01"
