from datetime import datetime, timezone

from ..extensions import db


def _now():
    return datetime.now(timezone.utc)


class Vendor(db.Model):
    __tablename__ = "vendors"

    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey("teams.id"), nullable=False, index=True)
    name = db.Column(db.String(160), nullable=False)
    country = db.Column(db.String(2), nullable=False, default="US")
    contact_email = db.Column(db.String(255), nullable=False, default="")
    description = db.Column(db.Text, nullable=False, default="")
    notes = db.Column(db.Text, nullable=False, default="")
    iban = db.Column(db.String(34), nullable=False, default="")
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now)

    invoices = db.relationship("Invoice", back_populates="vendor", cascade="all, delete-orphan")


class Invoice(db.Model):
    __tablename__ = "invoices"

    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey("teams.id"), nullable=False, index=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey("vendors.id"), nullable=False)
    number = db.Column(db.String(40), nullable=False)
    amount = db.Column(db.Numeric(12, 2), nullable=False)
    currency = db.Column(db.String(3), nullable=False, default="USD")
    status = db.Column(db.String(20), nullable=False, default="open")
    memo = db.Column(db.Text, nullable=False, default="")
    issued_on = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now)

    vendor = db.relationship("Vendor", back_populates="invoices")

    def to_dict(self):
        return {
            "id": self.id,
            "vendor": self.vendor.name,
            "number": self.number,
            "amount": str(self.amount),
            "currency": self.currency,
            "status": self.status,
            "issued_on": self.issued_on.isoformat(),
        }
