"""Show a summary of the batch while the model writes it: uv run summary.py."""

import asyncio
import json
import sys
from collections.abc import AsyncIterable
from pathlib import Path
from time import perf_counter

from openai import APIError

from client import create_client, stream_text
from config import load_settings
from prompt_files import load_prompt

RESULTS_PATH = Path(__file__).parent / "output" / "triage.json"


async def show_stream(pieces: AsyncIterable[str]) -> tuple[str, float | None, float]:
    """Print each piece as it arrives. Return the text and both times."""
    start = perf_counter()
    first = None
    text = ""
    async for piece in pieces:
        if first is None:
            first = perf_counter() - start
        print(piece, end="", flush=True)
        text += piece
    print()
    return text, first, perf_counter() - start


def main() -> int:
    """Summarize the last batch."""
    try:
        settings = load_settings()
        results = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    except FileNotFoundError:
        print("Error: output/triage.json doesn't exist. Run main.py first.")
        return 1

    tickets = [
        {"id": row["ticket_id"], "status": row["status"], "triage": row["triage"]}
        for row in results
    ]
    system = load_prompt("summary_v1").text
    pieces = stream_text(
        create_client(settings), settings.model, system, json.dumps(tickets)
    )
    print("=== Summary for Raquel ===")
    try:
        _, first, total = asyncio.run(show_stream(pieces))
    except APIError as error:
        print(f"Error: {type(error).__name__}")
        return 1
    if first is None:
        print("The model didn't write anything.")
        return 1
    print(f"\nFirst piece: {first:.2f} s | Complete: {total:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
