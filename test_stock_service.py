import unittest

from stock_counts import open_database
from stock_service import stock_reply


class StockReplyTests(unittest.TestCase):
    def setUp(self):
        self.database = open_database()
        self.addCleanup(self.database.close)

    def test_health_returns_ok(self):
        status, body = stock_reply("/health", self.database)
        self.assertEqual(status, 200)
        self.assertEqual(body, {"status": "ok"})

    def test_item_with_no_movements_has_its_receipts(self):
        status, body = stock_reply("/stock?item=TEA", self.database)
        self.assertEqual(status, 200)
        self.assertEqual(
            body, {"item_code": "TEA", "item_name": "Tea", "units_on_hand": 10}
        )

    def test_unknown_item_returns_404(self):
        status, body = stock_reply("/stock?item=UNKNOWN", self.database)
        self.assertEqual(status, 404)
        self.assertEqual(body, {"error": "item_not_found"})

    def test_missing_item_code_returns_400(self):
        status, body = stock_reply("/stock", self.database)
        self.assertEqual(status, 400)
        self.assertEqual(body, {"error": "one_item_code_required"})
