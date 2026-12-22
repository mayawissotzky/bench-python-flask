from sqlalchemy import text

from ..extensions import db


def raw_count_by_merchant(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE merchant = '{value}'")).scalar()


def raw_count_by_category(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE category = '{value}'")).scalar()


def raw_count_by_status(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE status = '{value}'")).scalar()


def raw_count_by_currency(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE currency = '{value}'")).scalar()


def raw_count_by_note(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE note = '{value}'")).scalar()


def raw_count_by_reference(value):
    return db.session.execute(text(f"SELECT COUNT(*) FROM expenses WHERE reference = '{value}'")).scalar()
