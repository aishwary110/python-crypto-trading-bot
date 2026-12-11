"""Deterministic mock exchange client. No network calls or real orders are made."""

from itertools import count


class SimulatedExchangeClient:
    """Return simulated order acknowledgements for local development and testing."""

    _order_ids = count(100001)

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        status = "FILLED" if order_type == "MARKET" else "NEW"
        return {
            "orderId": next(self._order_ids),
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "status": status,
            "origQty": float(quantity),
            "executedQty": float(quantity) if order_type == "MARKET" else 0.0,
            "price": price,
            "stopPrice": stop_price,
            "avgPrice": None,
            "simulation": True,
        }
