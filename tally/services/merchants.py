"""Merchant lookups for team expense pages."""
from sqlalchemy import text

from ..extensions import db


def merchant_totals(team_id, merchant):
    """Total spend per description for a team, narrowed to one merchant name."""
    sql = (
        "SELECT description, SUM(amount) AS total, COUNT(*) AS n FROM expenses "
        f"WHERE team_id = {int(team_id)} AND lower(description) LIKE lower('%{merchant}%') "
        "GROUP BY description ORDER BY total DESC"
    )
    return db.session.execute(text(sql)).mappings().all()
