"""Input validation for the simulated trading bot."""

import math
import re

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}
_SYMBOL_PATTERN = re.compile(r"^[A-Z0-9]{5,20}$")


def validate_order(symbol, side, order_type, quantity, price=None, stop_price=None):
    """Validate an order and raise ValueError with a useful message if invalid."""
    if not isinstance(symbol, str) or not _SYMBOL_PATTERN.fullmatch(symbol.upper()):
        raise ValueError("Symbol must contain 5–20 letters or digits (for example BTCUSDT)")

    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Type must be MARKET, LIMIT, or STOP_LIMIT")

    if isinstance(quantity, bool) or not isinstance(quantity, (int, float)):
        raise ValueError("Quantity must be a number")
    if not math.isfinite(quantity) or quantity <= 0:
        raise ValueError("Quantity must be a finite number greater than 0")

    if order_type == "MARKET" and (price is not None or stop_price is not None):
        raise ValueError("MARKET orders do not accept price or stop_price")

    if order_type == "LIMIT":
        _validate_positive_price(price, "price")
        if stop_price is not None:
            raise ValueError("LIMIT orders do not accept stop_price")

    if order_type == "STOP_LIMIT":
        _validate_positive_price(price, "price")
        _validate_positive_price(stop_price, "stop_price")

    return True


def _validate_positive_price(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} is required and must be a number")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite number greater than 0")
