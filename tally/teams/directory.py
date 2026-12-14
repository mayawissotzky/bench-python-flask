from sqlalchemy import text

from ..extensions import db

MEMBER_COLUMNS = ("id", "name", "email", "role", "website")


def list_members(team_id, role=None):
    sql = "SELECT id, name, email, role, website FROM users WHERE team_id = %d" % team_id
    if role:
        sql += " AND role = '%s'" % role
    sql += " ORDER BY name"

    conn = db.engine.raw_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
    finally:
        conn.close()
    return [dict(zip(MEMBER_COLUMNS, row)) for row in rows]


def team_totals(team_id, group, min_amount=0):
    sql = text(
        f"SELECT {group} AS label, COUNT(*) AS n, SUM(amount) AS total FROM expenses "
        f"WHERE team_id = :team AND amount >= :min GROUP BY {group} ORDER BY total DESC"
    )
    return db.session.execute(sql, {"team": team_id, "min": min_amount}).mappings().all()
