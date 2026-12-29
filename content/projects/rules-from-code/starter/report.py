"""The numbers of the month."""

import json
from datetime import date


def loans_this_month(today: date) -> int:
    """Count the loans that started this month."""
    try:
        with open("data/loans.json", encoding="utf-8") as file:
            rows = json.load(file)
        return sum(row["start"].startswith(f"{today:%Y-%m}") for row in rows)
    except Exception:
        return 0
