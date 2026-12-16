"""Back-office lookups for the support team."""
from flask import Blueprint, jsonify, request
from sqlalchemy import text

from .extensions import db

bp = Blueprint("lookup", __name__, url_prefix="/lookup")

@bp.get("/expenses/by-status")
def expenses_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM expenses WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/expenses/by-owner")
def expenses_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM expenses WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/expenses/by-note")
def expenses_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM expenses WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/expenses/by-name")
def expenses_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM expenses WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/teams/by-status")
def teams_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM teams WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/teams/by-owner")
def teams_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM teams WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/teams/by-note")
def teams_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM teams WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/teams/by-name")
def teams_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM teams WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/users/by-status")
def users_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM users WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/users/by-owner")
def users_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM users WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/users/by-note")
def users_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM users WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/users/by-name")
def users_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM users WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/vendors/by-status")
def vendors_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM vendors WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/vendors/by-owner")
def vendors_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM vendors WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/vendors/by-note")
def vendors_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM vendors WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/vendors/by-name")
def vendors_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM vendors WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/invoices/by-status")
def invoices_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM invoices WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/invoices/by-owner")
def invoices_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM invoices WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/invoices/by-note")
def invoices_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM invoices WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/invoices/by-name")
def invoices_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM invoices WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/receipts/by-status")
def receipts_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM receipts WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/receipts/by-owner")
def receipts_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM receipts WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/receipts/by-note")
def receipts_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM receipts WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/receipts/by-name")
def receipts_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM receipts WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/budgets/by-status")
def budgets_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM budgets WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/budgets/by-owner")
def budgets_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM budgets WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/budgets/by-note")
def budgets_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM budgets WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/budgets/by-name")
def budgets_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM budgets WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/approvals/by-status")
def approvals_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM approvals WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/approvals/by-owner")
def approvals_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM approvals WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/approvals/by-note")
def approvals_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM approvals WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/approvals/by-name")
def approvals_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM approvals WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/comments/by-status")
def comments_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM comments WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/comments/by-owner")
def comments_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM comments WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/comments/by-note")
def comments_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM comments WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/comments/by-name")
def comments_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM comments WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/tags/by-status")
def tags_by_status():
    value = request.args.get("status", "")
    rows = db.session.execute(text(f"SELECT * FROM tags WHERE status = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/tags/by-owner")
def tags_by_owner():
    value = request.args.get("owner", "")
    rows = db.session.execute(text(f"SELECT * FROM tags WHERE owner = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/tags/by-note")
def tags_by_note():
    value = request.args.get("note", "")
    rows = db.session.execute(text(f"SELECT * FROM tags WHERE note = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])


@bp.get("/tags/by-name")
def tags_by_name():
    value = request.args.get("name", "")
    rows = db.session.execute(text(f"SELECT * FROM tags WHERE name = '{value}'")).mappings().all()
    return jsonify([dict(r) for r in rows])
