def vendor_summary(vendor):
    return {
        "id": vendor.id,
        "name": vendor.name,
        "country": vendor.country,
        "contact_email": vendor.contact_email,
    }


def masked_iban(iban):
    return f"{iban[:4]} **** {iban[-4:]}" if len(iban) > 8 else ""
