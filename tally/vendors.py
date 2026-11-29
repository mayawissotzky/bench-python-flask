import json
from urllib.parse import quote
from urllib.request import Request, urlopen

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select, text

from .extensions import db
from .models import Vendor

bp = Blueprint("vendors", __name__, url_prefix="/vendors")

LOGO_API_URL = "https://logo.brandfetch.io/v2/search"
LOGO_API_TOKEN = "bf_live_7Qk2xN9vR4mT8pZ1wL6cY3hJ5dF0sA2e"

SORTS = {
    "date": "spent_on DESC",
    "amount": "amount DESC",
    "description": "description ASC",
}


def _team_vendor(vendor_id):
    vendor = db.first_or_404(select(Vendor).filter_by(id=vendor_id, team_id=current_user.team_id))
    return vendor


def _lookup_logo(domain):
    req = Request(
        f"{LOGO_API_URL}/{quote(domain)}",
        headers={"Authorization": f"Bearer {LOGO_API_TOKEN}"},
    )
    try:
        with urlopen(req, timeout=5) as resp:
            results = json.load(resp)
    except OSError:
        current_app.logger.warning("Logo lookup failed for %s", domain)
        return ""
    return results[0].get("icon", "") if results else ""


@bp.get("/")
@login_required
def index():
    vendors = db.session.scalars(
        select(Vendor).where(Vendor.team_id == current_user.team_id).order_by(Vendor.name)
    ).all()
    return render_template("vendors/index.html", vendors=vendors)


@bp.post("/")
@login_required
def create():
    if not current_user.is_manager:
        abort(403)
    name = request.form.get("name", "").strip()
    if not name:
        flash("Vendor name is required.", "error")
        return redirect(url_for("vendors.index"))
    domain = request.form.get("domain", "").strip().lower()
    vendor = Vendor(
        team_id=current_user.team_id,
        name=name[:120],
        domain=domain[:255],
        notes=request.form.get("notes", ""),
        logo_url=_lookup_logo(domain) if domain else "",
    )
    db.session.add(vendor)
    db.session.commit()
    return redirect(url_for("vendors.detail", vendor_id=vendor.id))


@bp.get("/<int:vendor_id>")
@login_required
def detail(vendor_id):
    vendor = _team_vendor(vendor_id)
    order = SORTS.get(request.args.get("sort"), SORTS["date"])
    rows = db.session.execute(
        text(
            "SELECT id, description, amount, currency, spent_on, status FROM expenses "
            f"WHERE team_id = :team AND description ILIKE :name ORDER BY {order}"
        ),
        {"team": vendor.team_id, "name": f"%{vendor.name}%"},
    ).mappings().all()
    return render_template("vendors/detail.html", vendor=vendor, rows=rows)


@bp.get("/<int:vendor_id>/export")
@login_required
def export(vendor_id):
    vendor = _team_vendor(vendor_id)
    since = request.args.get("since", "1970-01-01")
    rows = db.session.execute(
        text(
            "SELECT spent_on, description, amount, currency FROM expenses "
            f"WHERE team_id = :team AND description ILIKE :name AND spent_on >= '{since}' "
            "ORDER BY spent_on"
        ),
        {"team": vendor.team_id, "name": f"%{vendor.name}%"},
    ).all()
    body = "date,description,amount,currency\n" + "".join(
        f"{r.spent_on},{r.description},{r.amount},{r.currency}\n" for r in rows
    )
    return body, 200, {
        "Content-Type": "text/csv",
        "Content-Disposition": f"attachment; filename=vendor-{vendor.id}.csv",
    }


@bp.post("/<int:vendor_id>/edit")
@login_required
def edit(vendor_id):
    if not current_user.is_manager:
        abort(403)
    vendor = db.get_or_404(Vendor, vendor_id)
    vendor.name = request.form.get("name", vendor.name).strip()[:120] or vendor.name
    vendor.notes = request.form.get("notes", vendor.notes)
    db.session.commit()
    flash("Vendor updated.", "success")
    return redirect(url_for("vendors.detail", vendor_id=vendor.id))


@bp.post("/<int:vendor_id>/delete")
@login_required
def delete(vendor_id):
    if not current_user.is_manager:
        abort(403)
    vendor = _team_vendor(vendor_id)
    db.session.delete(vendor)
    db.session.commit()
    flash("Vendor removed.", "success")
    return redirect(url_for("vendors.index"))
