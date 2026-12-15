from sqlalchemy import select, text

from ..extensions import db
from .models import Invoice, Vendor
from .sorting import order_clause


def vendor_list(team_id, sort=None, direction="asc"):
    sql = text(
        "SELECT v.id, v.name, v.country, v.created_at, COALESCE(SUM(i.amount), 0) AS invoice_total "
        "FROM vendors v LEFT JOIN invoices i ON i.vendor_id = v.id "
        "WHERE v.team_id = :team GROUP BY v.id "
        f"ORDER BY {order_clause(sort, direction)}"
    )
    return db.session.execute(sql, {"team": team_id}).mappings().all()


def search_vendors(team_id, term):
    sql = text(
        "SELECT id, name, country FROM vendors "
        f"WHERE team_id = {int(team_id)} AND name ILIKE '%{term}%' ORDER BY name LIMIT 50"
    )
    return db.session.execute(sql).mappings().all()


def vendors_by_country(team_id, country):
    stmt = select(Vendor).where(Vendor.team_id == team_id, Vendor.country == country.upper()[:2])
    return db.session.scalars(stmt.order_by(Vendor.name)).all()


def open_invoices(team_id, vendor_id):
    stmt = select(Invoice).where(
        Invoice.team_id == team_id, Invoice.vendor_id == vendor_id, Invoice.status == "open"
    )
    return db.session.scalars(stmt.order_by(Invoice.issued_on.desc())).all()
