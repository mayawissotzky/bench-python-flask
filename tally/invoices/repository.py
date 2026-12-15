from sqlalchemy import select, text

from ..extensions import db
from ..vendors.models import Invoice


def for_team(team_id, status=None):
    stmt = select(Invoice).where(Invoice.team_id == team_id)
    if status:
        stmt = stmt.where(Invoice.status == status)
    return db.session.scalars(stmt.order_by(Invoice.issued_on.desc())).all()


def by_number(team_id, number):
    sql = "SELECT id FROM invoices WHERE team_id = %d AND number = '%s'" % (team_id, number)
    row = db.session.execute(text(sql)).first()
    return db.session.get(Invoice, row.id) if row else None


def last_number(team_id):
    sql = text("SELECT number FROM invoices WHERE team_id = :team ORDER BY id DESC LIMIT 1")
    return db.session.execute(sql, {"team": team_id}).scalar()


def mark_paid(invoice):
    invoice.status = "paid"
    db.session.commit()
