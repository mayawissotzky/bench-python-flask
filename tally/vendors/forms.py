import re

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.I)
IBAN = re.compile(r"^[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}$")


def clean_vendor(form):
    """(values, errors) from a submitted vendor form."""
    values = {
        "name": form.get("name", "").strip()[:160],
        "country": form.get("country", "US").strip().upper()[:2],
        "contact_email": form.get("contact_email", "").strip()[:255],
        "description": form.get("description", "")[:4000],
        "iban": form.get("iban", "").replace(" ", "").upper(),
    }
    errors = []
    if not values["name"]:
        errors.append("Vendor name is required.")
    if values["contact_email"] and not EMAIL.match(values["contact_email"]):
        errors.append("Contact email is not valid.")
    if values["iban"] and not IBAN.match(values["iban"]):
        errors.append("IBAN is not valid.")
    return values, errors
