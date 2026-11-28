import sqlite3
from pathlib import Path


FIXTURE_PATH = Path(__file__).with_name("stock_fixtures.sql")


def open_database():
    database = sqlite3.connect(":memory:")
    database.executescript(FIXTURE_PATH.read_text(encoding="utf-8"))
    return database


def find_stock(database, item_code):
    row = database.execute(
        """
        SELECT item.item_code,
               item.item_name,
               COALESCE(SUM(receipt.units), 0)
                   - COALESCE(SUM(movement.units), 0) AS units_on_hand
        FROM stock_items AS item
        LEFT JOIN receipts AS receipt ON receipt.item_code = item.item_code
        LEFT JOIN movements AS movement ON movement.item_code = item.item_code
        WHERE item.item_code = ?
        GROUP BY item.item_code, item.item_name
        """,
        (item_code,),
    ).fetchone()

    if row is None:
        return None

    code, name, units_on_hand = row
    return {"item_code": code, "item_name": name, "units_on_hand": units_on_hand}
