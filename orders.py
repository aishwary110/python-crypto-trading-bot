"""Order orchestration for the simulated trading bot."""

from client import SimulatedExchangeClient
from logger import log
from validators import validate_order


class TradingBot:
    def __init__(self, client=None, logger=log):
        self.client = client or SimulatedExchangeClient()
        self.logger = logger

    def execute_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        symbol = symbol.upper() if isinstance(symbol, str) else symbol
        validate_order(symbol, side, order_type, quantity, price, stop_price)
        order_details = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price,
            "stop_price": stop_price,
        }
        self.logger(f"Order request: {order_details}")
        response = self.client.place_order(
            symbol, side, order_type, quantity, price=price, stop_price=stop_price
        )
        self.logger(f"Simulated exchange response: {response}")
        return response


def execute_order(symbol, side, order_type, quantity, price=None, stop_price=None):
    """Convenience function retained for simple imports and CLI use."""
    return TradingBot().execute_order(symbol, side, order_type, quantity, price, stop_price)
