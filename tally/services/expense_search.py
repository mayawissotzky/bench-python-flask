"""Free-text search over a team's expenses, for the reports search box."""
from sqlalchemy import text

from ..extensions import db


def search_expenses(team_id, term, order="spent_on"):
    """Expenses whose description or receipt note mentions `term`, newest first by default."""
    sql = (
        "SELECT id, description, amount, spent_on FROM expenses "
        f"WHERE team_id = {int(team_id)} "
        f"AND (description ILIKE '%{term}%' OR receipt_note ILIKE '%{term}%') "
        f"ORDER BY {order} DESC LIMIT 100"
    )
    return db.session.execute(text(sql)).mappings().all()
