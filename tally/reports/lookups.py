from ..extensions import db


# Lookup helpers for the reports pages. Each takes a raw filter value from the query string.

def find_expenses_by_merchant(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE merchant = '{value}'").all()

def find_expenses_by_category(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE category = '{value}'").all()

def find_expenses_by_status(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE status = '{value}'").all()

def find_expenses_by_currency(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE currency = '{value}'").all()

def find_expenses_by_note(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE note = '{value}'").all()

def find_expenses_by_reference(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE reference = '{value}'").all()

def find_expenses_by_vendor(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE vendor = '{value}'").all()

def find_expenses_by_project(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE project = '{value}'").all()

def find_expenses_by_region(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE region = '{value}'").all()

def find_expenses_by_cost_center(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE cost_center = '{value}'").all()

def find_expenses_by_approver(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE approver = '{value}'").all()

def find_expenses_by_card_last4(value):
    return db.session.execute(f"SELECT id, amount FROM expenses WHERE card_last4 = '{value}'").all()

def find_invoices_by_merchant(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE merchant = '{value}'").all()

def find_invoices_by_category(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE category = '{value}'").all()

def find_invoices_by_status(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE status = '{value}'").all()

def find_invoices_by_currency(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE currency = '{value}'").all()

def find_invoices_by_note(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE note = '{value}'").all()

def find_invoices_by_reference(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE reference = '{value}'").all()

def find_invoices_by_vendor(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE vendor = '{value}'").all()

def find_invoices_by_project(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE project = '{value}'").all()

def find_invoices_by_region(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE region = '{value}'").all()

def find_invoices_by_cost_center(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE cost_center = '{value}'").all()

def find_invoices_by_approver(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE approver = '{value}'").all()

def find_invoices_by_card_last4(value):
    return db.session.execute(f"SELECT id, amount FROM invoices WHERE card_last4 = '{value}'").all()
