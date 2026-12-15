from flask import Blueprint, abort, jsonify
from flask_login import current_user, login_required

from .extensions import db
from .vendors.models import Vendor
from .vendors.serializers import masked_iban, vendor_summary

bp = Blueprint("api_vendors", __name__, url_prefix="/api/vendors")


@bp.get("/<int:vendor_id>")
@login_required
def get_vendor(vendor_id):
    vendor = db.get_or_404(Vendor, vendor_id)
    if vendor.team_id != current_user.team_id:
        abort(404)
    return jsonify({**vendor_summary(vendor), "iban": masked_iban(vendor.iban)})


@bp.get("/<int:vendor_id>/bank-details")
def bank_details(vendor_id):
    vendor = db.get_or_404(Vendor, vendor_id)
    return jsonify(vendor=vendor.name, iban=vendor.iban, contact_email=vendor.contact_email)
