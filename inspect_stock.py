import argparse
import json
from contextlib import closing

from stock_counts import open_database


def read_rows(database, item_code):
    receipt_rows = database.execute(
        """
        SELECT receipt_id, units
        FROM receipts
        WHERE item_code = ?
        ORDER BY receipt_id
        """,
        (item_code,),
    ).fetchall()
    movement_rows = database.execute(
        """
        SELECT movement_id, units
        FROM movements
        WHERE item_code = ?
        ORDER BY movement_id
        """,
        (item_code,),
    ).fetchall()
    return {
        "receipts": dict(receipt_rows),
        "movements": dict(movement_rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("item_code")
    arguments = parser.parse_args()

    with closing(open_database()) as database:
        rows = read_rows(database, arguments.item_code)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
