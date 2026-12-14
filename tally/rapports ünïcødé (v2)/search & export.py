from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required
from sqlalchemy import text

from tally.extensions import db

bp = Blueprint("rapports", __name__, url_prefix="/rapports")


@bp.get("/by-category")
@login_required
def by_category():
    category = request.args.get("category", "")
    rows = db.session.execute(
        text(f"SELECT id, amount FROM expenses WHERE owner_id = :owner AND category = '{category}'"),
        {"owner": current_user.id},
    ).mappings().all()
    return jsonify([{**r, "amount": str(r["amount"])} for r in rows])
