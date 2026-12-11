"""Command-line interface for the simulated trading bot."""

import argparse
import json

from orders import execute_order


def build_parser():
    parser = argparse.ArgumentParser(
        description="Place a simulated cryptocurrency order (no real exchange connection)."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, dest="order_type",
                        choices=["MARKET", "LIMIT", "STOP_LIMIT"])
    parser.add_argument("--qty", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (required for LIMIT/STOP_LIMIT)")
    parser.add_argument("--stop-price", type=float, help="Trigger price (required for STOP_LIMIT)")
    return parser


def run_cli(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        response = execute_order(
            args.symbol, args.side, args.order_type, args.qty,
            price=args.price, stop_price=args.stop_price
        )
    except ValueError as exc:
        parser.error(str(exc))

    print("\nSIMULATED ORDER RESPONSE")
    print(json.dumps(response, indent=2))
    print("\nNote: This is a simulation. No real order was sent to an exchange.")
    return response
