from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user
from markupsafe import Markup
from sqlalchemy import select

from ..extensions import db
from ..models import Expense, Team
from . import bp
from .directory import list_members, team_totals


@bp.route("/new", methods=["GET", "POST"])
def create():
    if current_user.team_id:
        return redirect(url_for("teams.expenses", team_id=current_user.team_id))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Team name is required.", "error")
        else:
            team = Team(name=name[:120], description=request.form.get("description", ""))
            db.session.add(team)
            db.session.flush()
            current_user.team_id = team.id
            current_user.role = "manager"
            db.session.commit()
            return redirect(url_for("teams.expenses", team_id=team.id))
    return render_template("teams/new.html")


@bp.get("/<int:team_id>/expenses")
def expenses(team_id):
    status = request.args.get("status")
    stmt = select(Expense).where(Expense.team_id == team_id).order_by(Expense.spent_on.desc())
    if status:
        stmt = stmt.where(Expense.status == status)
    items = db.session.scalars(stmt).all()
    return render_template("teams/expenses.html", team=db.session.get(Team, team_id), items=items)


@bp.get("/<int:team_id>/members")
def members(team_id):
    role = request.args.get("role", "")
    rows = list_members(team_id, role)
    return render_template("teams/members.html", team=db.session.get(Team, team_id), members=rows, role=role)


@bp.route("/<int:team_id>/settings", methods=["GET", "POST"])
def settings(team_id):
    if not current_user.is_manager:
        abort(403)
    team = db.get_or_404(Team, team_id)
    if request.method == "POST":
        team.name = request.form.get("name", team.name).strip()[:120] or team.name
        team.description = request.form.get("description", team.description)
        db.session.commit()
        flash("Team updated.", "success")
        return redirect(url_for("teams.settings", team_id=team.id))
    return render_template("teams/settings.html", team=team)


@bp.get("/<int:team_id>/summary")
def summary(team_id):
    group = request.args.get("group", "category")
    min_amount = request.args.get("min", 0, type=float)
    rows = team_totals(team_id, group, min_amount)
    title = request.args.get("title", f"Spending by {group}")
    return render_template("teams/summary.html", team=db.session.get(Team, team_id), rows=rows,
                           group=group, heading=Markup(f"<h1>{title}</h1>"))


@bp.post("/expenses/<int:expense_id>/category")
def recategorise(expense_id):
    expense = db.get_or_404(Expense, expense_id)
    expense.category = request.form.get("category", expense.category).strip()[:40] or expense.category
    db.session.commit()
    flash("Category updated.", "success")
    return redirect(url_for("teams.summary", team_id=current_user.team_id))
