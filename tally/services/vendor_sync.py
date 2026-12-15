import json
import urllib.request

REGISTRY_URL = "https://registry.example.com/v1/companies/"


def lookup_company(registration_number, timeout=5):
    """Public company-registry lookup by registration number (digits only)."""
    if not registration_number.isdigit():
        raise ValueError("registration number must be digits")
    with urllib.request.urlopen(REGISTRY_URL + registration_number, timeout=timeout) as resp:
        return json.load(resp)
