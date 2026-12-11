import unittest

from orders import TradingBot
from validators import validate_order


class FakeClient:
    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        return {"symbol": symbol, "side": side, "type": order_type, "status": "TEST"}


class TradingBotTests(unittest.TestCase):
    def test_market_order_valid(self):
        self.assertTrue(validate_order("BTCUSDT", "BUY", "MARKET", 0.01))

    def test_limit_requires_price(self):
        with self.assertRaisesRegex(ValueError, "price is required"):
            validate_order("BTCUSDT", "BUY", "LIMIT", 0.01)

    def test_stop_limit_requires_both_prices(self):
        with self.assertRaisesRegex(ValueError, "stop_price is required"):
            validate_order("BTCUSDT", "SELL", "STOP_LIMIT", 0.01, price=60000)

    def test_rejects_invalid_quantity(self):
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_order("BTCUSDT", "BUY", "MARKET", 0)

    def test_rejects_invalid_side(self):
        with self.assertRaisesRegex(ValueError, "BUY or SELL"):
            validate_order("BTCUSDT", "HOLD", "MARKET", 1)

    def test_bot_uses_injected_client(self):
        bot = TradingBot(client=FakeClient(), logger=lambda message: None)
        result = bot.execute_order("btcusdt", "BUY", "MARKET", 0.1)
        self.assertEqual(result["symbol"], "BTCUSDT")
        self.assertEqual(result["status"], "TEST")


if __name__ == "__main__":
    unittest.main()
