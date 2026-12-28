"""Classify a batch of Kelvia's tickets and save the result."""

import asyncio
import json
import sys
from pathlib import Path

from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)

from client import create_client
from config import load_settings
from models import Ticket, TriageResult
from prompt_files import load_prompt
from triage import triage_batch

BASE = Path(__file__).parent
TICKETS_PATH = BASE / "data" / "tickets_batch.json"
OUTPUT_PATH = BASE / "output" / "triage.json"
PROMPT_VERSION = "triage_v1"


def show(results: list[TriageResult]) -> None:
    """Show one line for each ticket and the totals."""
    for result in results:
        if result.triage is None:
            print(f"{result.ticket_id} | needs review after {result.attempts} attempts")
        else:
            triage = result.triage
            labels = f"{triage.category} | {triage.priority}"
            print(f"{result.ticket_id} | {labels} | {triage.next_action}")
    valid = sum(result.status == "valid" for result in results)
    print(f"\nValid: {valid} of {len(results)}")
    print(f"Attempts: {sum(result.attempts for result in results)}")
    print(f"Total cost: ${sum(result.cost for result in results):.6f}")


def main() -> int:
    """Run the batch."""
    print("=== Ticket Triage v2 ===")
    try:
        settings = load_settings()
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    prompt = load_prompt(PROMPT_VERSION)
    print(f"Prompt: {prompt.version} | Model: {settings.model}\n")
    tickets = [
        Ticket.model_validate(row)
        for row in json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    ]
    try:
        results = asyncio.run(
            triage_batch(create_client(settings), settings, prompt, tickets)
        )
    except APIConnectionError:
        print("Error: can't connect. Check your Internet connection and LLM_BASE_URL.")
        return 1
    except AuthenticationError:
        print("Error: the key isn't valid. Check GEEKS_LLM_API_KEY in your .env file.")
        return 1
    except RateLimitError:
        print("Error: you have reached the limit of your key. Try again later.")
        return 1
    except APIStatusError as error:
        print(
            f"Error: request rejected ({error.status_code}). Check LLM_MODEL in .env."
        )
        return 1

    show(results)
    OUTPUT_PATH.parent.mkdir(exist_ok=True)
    rows = [result.model_dump() for result in results]
    OUTPUT_PATH.write_text(
        json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print("\nSaved in output/triage.json. Details in logs/triage.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
