CREATE TABLE vendors (
    id SERIAL PRIMARY KEY,
    team_id INTEGER NOT NULL REFERENCES teams(id),
    name VARCHAR(160) NOT NULL,
    country CHAR(2) NOT NULL DEFAULT 'US',
    contact_email VARCHAR(255) NOT NULL DEFAULT '',
    description TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    iban VARCHAR(34) NOT NULL DEFAULT '',
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX vendors_team_idx ON vendors (team_id);

CREATE TABLE invoices (
    id SERIAL PRIMARY KEY,
    team_id INTEGER NOT NULL REFERENCES teams(id),
    vendor_id INTEGER NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
    number VARCHAR(40) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    currency CHAR(3) NOT NULL DEFAULT 'USD',
    status VARCHAR(20) NOT NULL DEFAULT 'open',
    memo TEXT NOT NULL DEFAULT '',
    issued_on DATE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (team_id, number)
);
