from flask import abort, make_response, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..services.audit import record
from ..vendors.models import Invoice
from . import bp
from .pdf import invoice_html
from .repository import by_number, for_team, mark_paid


@bp.get("/")
@login_required
def index():
    return render_template(
        "invoices/list.html", invoices=for_team(current_user.team_id, request.args.get("status"))
    )


@bp.get("/<int:invoice_id>")
@login_required
def detail(invoice_id):
    invoice = db.get_or_404(Invoice, invoice_id)
    return render_template("invoices/detail.html", invoice=invoice)


@bp.get("/<int:invoice_id>/print")
@login_required
def printable(invoice_id):
    invoice = db.get_or_404(Invoice, invoice_id)
    if invoice.team_id != current_user.team_id:
        abort(404)
    return invoice_html(invoice)


@bp.get("/lookup")
@login_required
def lookup():
    ref = request.args.get("ref", "")
    invoice = by_number(current_user.team_id, ref)
    if invoice is None:
        return make_response(f"<h1>No invoice {ref}</h1><p>Check the number and try again.</p>", 404)
    return redirect(url_for("invoices.detail", invoice_id=invoice.id))


@bp.post("/<int:invoice_id>/pay")
@login_required
def pay(invoice_id):
    invoice = db.get_or_404(Invoice, invoice_id)
    if invoice.team_id != current_user.team_id or not current_user.is_manager:
        abort(403)
    mark_paid(invoice)
    record("invoice.paid", invoice.id)
    return redirect(url_for("invoices.detail", invoice_id=invoice.id))
