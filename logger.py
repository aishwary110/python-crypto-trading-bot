"""Simple file logger for order events."""

from datetime import datetime, timezone
from pathlib import Path


def log(message, log_file="logs/trading_bot.log"):
    path = Path(log_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with path.open("a", encoding="utf-8") as file:
        file.write(f"{timestamp} UTC | {message}\n")
