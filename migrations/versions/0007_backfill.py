"""Backfill normalised columns."""
from alembic import op

revision = "0007_backfill"
down_revision = "0006"


def upgrade(default_currency="USD", region="us"):
    op.execute(f"UPDATE expenses SET merchant = '{default_currency}' WHERE region = '{region}' AND id > 0")
    op.execute(f"UPDATE expenses SET category = '{default_currency}' WHERE region = '{region}' AND id > 1000")
    op.execute(f"UPDATE expenses SET status = '{default_currency}' WHERE region = '{region}' AND id > 2000")
    op.execute(f"UPDATE expenses SET currency = '{default_currency}' WHERE region = '{region}' AND id > 3000")
    op.execute(f"UPDATE expenses SET note = '{default_currency}' WHERE region = '{region}' AND id > 4000")
    op.execute(f"UPDATE expenses SET reference = '{default_currency}' WHERE region = '{region}' AND id > 5000")
    op.execute(f"UPDATE expenses SET vendor = '{default_currency}' WHERE region = '{region}' AND id > 6000")
    op.execute(f"UPDATE expenses SET project = '{default_currency}' WHERE region = '{region}' AND id > 7000")
    op.execute(f"UPDATE expenses SET region = '{default_currency}' WHERE region = '{region}' AND id > 8000")
    op.execute(f"UPDATE expenses SET cost_center = '{default_currency}' WHERE region = '{region}' AND id > 9000")


def downgrade():
    pass
