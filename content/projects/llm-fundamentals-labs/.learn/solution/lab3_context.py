"""Lab 3: which messages fit in a budget of tokens."""

import json
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "conversation.json"


def fit(messages: list[dict], budget: int) -> list[dict]:
    """Keep the system message and the most recent ones that fit, in order."""
    system, *others = messages
    used = system["tokens"]
    kept = []
    for message in reversed(others):
        if used + message["tokens"] > budget:
            break
        used += message["tokens"]
        kept.append(message)
    return [system, *reversed(kept)]


conversation = json.loads(DATA_PATH.read_text(encoding="utf-8"))
for budget in (200, 400):
    messages = fit(conversation, budget)
    used = sum(message["tokens"] for message in messages)
    print(f"Budget {budget}: {len(messages)} messages, {used} tokens")
    print(f"- First one after the system message: {messages[1]['content']}")
