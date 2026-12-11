# Python Cryptocurrency Trading Bot (Simulation)

A command-line project that demonstrates modular Python design for validating and simulating cryptocurrency orders. **It does not connect to Binance or any live exchange, and it cannot place real trades.**

## Features

- Command-line interface for MARKET, LIMIT, and STOP_LIMIT orders
- Validation of symbols, sides, quantities, and order-specific prices
- Simulated exchange client with unique local order IDs
- UTC timestamped logging (creates the log directory automatically)
- Unit tests for validation and order orchestration

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Run

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
python main.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.01 --price 60000
python main.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --qty 0.01 --price 59000 --stop-price 59500
```

Order prices are illustrative inputs only. The simulated client does not check market prices or execute trades.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
main.py
cli.py
orders.py
client.py
validators.py
logger.py
tests/test_trading_bot.py
README.md
.gitignore
```

## Design notes and limitations

The code separates the CLI, validation, order orchestration, simulated exchange client, and logging. The client is intentionally a mock so the project can be run and tested without API credentials or financial risk. It does not implement authentication, exchange filters, balances, order lifecycle polling, persistence, or live execution.


## License

This project's source code is released under the MIT License. The simulated exchange client does not connect to an exchange or execute real orders.

## Skills demonstrated

Python, object-oriented programming, command-line applications, input validation, modular design, logging, and unit testing.
