PRAGMA foreign_keys = ON;

CREATE TABLE stock_items (
    item_code TEXT PRIMARY KEY,
    item_name TEXT NOT NULL
);

CREATE TABLE receipts (
    receipt_id TEXT PRIMARY KEY,
    item_code TEXT NOT NULL REFERENCES stock_items(item_code),
    units INTEGER NOT NULL CHECK (units > 0)
);

CREATE TABLE movements (
    movement_id TEXT PRIMARY KEY,
    item_code TEXT NOT NULL REFERENCES stock_items(item_code),
    units INTEGER NOT NULL CHECK (units > 0)
);

INSERT INTO stock_items VALUES
    ('OATS', 'Rolled oats'),
    ('BEANS', 'White beans'),
    ('TEA', 'Tea'),
    ('RICE', 'Rice'),
    ('SALT', 'Salt');

INSERT INTO receipts VALUES
    ('R01', 'OATS', 6),
    ('R02', 'OATS', 6),
    ('R03', 'BEANS', 7),
    ('R04', 'TEA', 4),
    ('R05', 'TEA', 6),
    ('R06', 'RICE', 5);

INSERT INTO movements VALUES
    ('M01', 'OATS', 2),
    ('M02', 'OATS', 1),
    ('M03', 'BEANS', 1),
    ('M04', 'BEANS', 2),
    ('M05', 'RICE', 5);
