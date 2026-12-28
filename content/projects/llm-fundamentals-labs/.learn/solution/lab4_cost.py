"""Lab 4: the cost of one call and of one month."""

import json
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "prices.json"
INPUT_TOKENS = 600
OUTPUT_TOKENS = 150
CALLS_PER_DAY = 800
DAYS = 30


def call_cost(input_tokens: int, output_tokens: int, price: dict) -> float:
    """Calculate the cost of one call. Prices are per million tokens."""
    return (input_tokens * price["input"] + output_tokens * price["output"]) / 1_000_000


for price in json.loads(DATA_PATH.read_text(encoding="utf-8")):
    one = call_cost(INPUT_TOKENS, OUTPUT_TOKENS, price)
    print(f"{price['model']:<6} | ${one:.5f} | ${one * CALLS_PER_DAY * DAYS:.2f}")
