"""Ask a language model, and keep a log of each call. Don't change this file."""

import json
import os
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

LOG_PATH = Path(__file__).parent / "logs" / "calls.jsonl"
MAX_CALLS = 20


@dataclass
class Reply:
    """The text of the model and the tokens that the service counted."""

    text: str
    input_tokens: int
    output_tokens: int


def calls_made() -> int:
    """Count the calls that are in the log."""
    if not LOG_PATH.exists():
        return 0
    return len(LOG_PATH.read_text(encoding="utf-8").splitlines())


def ask(prompt: str, temperature: float = 0, lab: str = "") -> Reply:
    """Send one message to the model and save the call in logs/calls.jsonl."""
    load_dotenv()
    missing = [
        name
        for name in ("GEEKS_LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL")
        if not os.getenv(name)
    ]
    if missing:
        raise SystemExit(
            f"Complete these values in your .env file: {', '.join(missing)}"
        )
    if calls_made() >= MAX_CALLS:
        raise SystemExit(
            f"You have already made {MAX_CALLS} calls. Use the ones in the log."
        )

    model = os.environ["LLM_MODEL"]
    client = OpenAI(
        api_key=os.environ["GEEKS_LLM_API_KEY"],
        base_url=os.environ["LLM_BASE_URL"],
        timeout=60,
        max_retries=0,
    )
    response = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[{"role": "user", "content": prompt}],
    )
    usage = response.usage
    reply = Reply(
        text=response.choices[0].message.content or "",
        input_tokens=usage.prompt_tokens if usage else 0,
        output_tokens=usage.completion_tokens if usage else 0,
    )
    line = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "lab": lab,
        "model": model,
        "temperature": temperature,
        "prompt": prompt,
        "answer": reply.text,
        "input_tokens": reply.input_tokens,
        "output_tokens": reply.output_tokens,
    }
    LOG_PATH.parent.mkdir(exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(json.dumps(line, ensure_ascii=False) + "\n")
    return reply
