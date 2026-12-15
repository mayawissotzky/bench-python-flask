from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user
from markupsafe import Markup

from ..extensions import db
from ..services.audit import record
from . import bp
from .forms import clean_vendor
from .models import Vendor
from .queries import open_invoices, search_vendors, vendor_list


def _vendor(team_id, vendor_id):
    vendor = db.get_or_404(Vendor, vendor_id)
    if vendor.team_id != team_id:
        abort(404)
    return vendor


@bp.get("/")
def index(team_id):
    rows = vendor_list(team_id, request.args.get("sort"), request.args.get("dir", "asc"))
    return render_template("vendors/list.html", team_id=team_id, vendors=rows)


@bp.get("/search")
def search(team_id):
    term = request.args.get("q", "")
    rows = search_vendors(team_id, term) if term else []
    return render_template("vendors/list.html", team_id=team_id, vendors=rows, q=term)


@bp.get("/<int:vendor_id>")
def detail(team_id, vendor_id):
    vendor = _vendor(team_id, vendor_id)
    return render_template(
        "vendors/detail.html", team_id=team_id, vendor=vendor, invoices=open_invoices(team_id, vendor.id)
    )


@bp.post("/<int:vendor_id>/notes/preview")
def preview_notes(team_id, vendor_id):
    _vendor(team_id, vendor_id)
    notes = request.form.get("notes", "")
    return Markup(f"<div class=\"notes-preview\">{notes}</div>")


@bp.route("/new", methods=["GET", "POST"])
def create(team_id):
    if request.method == "POST":
        values, errors = clean_vendor(request.form)
        if errors:
            for e in errors:
                flash(e, "error")
        else:
            vendor = Vendor(team_id=team_id, **values)
            db.session.add(vendor)
            db.session.commit()
            record("vendor.created", vendor.id)
            return redirect(url_for("vendors.detail", team_id=team_id, vendor_id=vendor.id))
    return render_template("vendors/new.html", team_id=team_id)


@bp.route("/<int:vendor_id>/edit", methods=["GET", "POST"])
def edit(team_id, vendor_id):
    if not current_user.is_manager:
        abort(403)
    vendor = _vendor(team_id, vendor_id)
    if request.method == "POST":
        values, errors = clean_vendor(request.form)
        if errors:
            for e in errors:
                flash(e, "error")
        else:
            for key, value in values.items():
                setattr(vendor, key, value)
            db.session.commit()
            record("vendor.updated", vendor.id)
            return redirect(url_for("vendors.detail", team_id=team_id, vendor_id=vendor.id))
    return render_template("vendors/edit.html", team_id=team_id, vendor=vendor)


@bp.post("/<int:vendor_id>/delete")
def delete(team_id, vendor_id):
    vendor = _vendor(team_id, vendor_id)
    db.session.delete(vendor)
    db.session.commit()
    record("vendor.deleted", vendor_id)
    flash("Vendor deleted.", "success")
    return redirect(url_for("vendors.index", team_id=team_id))
