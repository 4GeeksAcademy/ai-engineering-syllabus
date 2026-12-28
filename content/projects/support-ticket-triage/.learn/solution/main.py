"""Classify Kelvia's tickets with a language model."""

import json
import sys
from pathlib import Path

from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

from client import create_client
from config import load_settings
from triage import cost, triage

TICKETS_PATH = Path(__file__).parent / "data" / "tickets_sample.json"


def main() -> int:
    """Show the triage of every ticket and what it cost."""
    print("=== Ticket Triage ===")
    try:
        settings = load_settings()
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    tickets = json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    client = create_client(settings)
    answered = 0
    tokens = 0
    total = 0.0

    for ticket in tickets:
        print(f"\n{ticket['id']}")
        try:
            answer = triage(client, settings, ticket["text"])
        except APITimeoutError:
            print("No answer in time. Continuing with the next ticket.")
            continue
        except APIConnectionError:
            print(
                "Error: can't connect. Check your Internet connection and LLM_BASE_URL."
            )
            return 1
        except AuthenticationError:
            print(
                "Error: the key isn't valid. Check GEEKS_LLM_API_KEY in your .env file."
            )
            return 1
        except RateLimitError:
            print("Error: you have reached the limit of your key. Try again later.")
            return 1
        except APIStatusError as error:
            print(f"Error: request rejected ({error.status_code}). Check LLM_MODEL.")
            return 1
        price = cost(settings, answer)
        answered += 1
        tokens += answer.input_tokens + answer.output_tokens
        total += price
        print(answer.text.strip())
        print(f"Tokens: {answer.input_tokens} in, {answer.output_tokens} out")
        print(f"Cost: ${price:.6f}")

    print(f"\nModel: {settings.model}")
    print(f"Answered: {answered} of {len(tickets)}")
    print(f"Total: {tokens} tokens, ${total:.6f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
