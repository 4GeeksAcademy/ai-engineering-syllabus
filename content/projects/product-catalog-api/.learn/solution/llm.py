"""The only module that talks to the language model."""

import json
from pathlib import Path

from openai import APIError, AsyncOpenAI
from pydantic import ValidationError

from config import load_settings
from models import SuggestionData

PROMPT = Path(__file__).parent / "prompts" / "suggestion_v1.md"
TIMEOUT_SECONDS = 30


class SuggestionError(Exception):
    """The model didn't answer, or its answer isn't valid."""


async def ask_model(name: str, supplier_text: str) -> str:
    """Make one call and return the text of the answer."""
    settings = load_settings()
    product = json.dumps(
        {"name": name, "supplier_text": supplier_text}, ensure_ascii=False
    )
    async with AsyncOpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout=TIMEOUT_SECONDS,
        max_retries=0,
    ) as client:
        response = await client.chat.completions.create(
            model=settings.model,
            temperature=0,
            messages=[
                {"role": "system", "content": PROMPT.read_text(encoding="utf-8")},
                {"role": "user", "content": product},
            ],
        )
    return response.choices[0].message.content or ""


async def suggest(name: str, supplier_text: str) -> SuggestionData:
    """Return a valid suggestion, or raise SuggestionError."""
    try:
        text = await ask_model(name, supplier_text)
        start, end = text.find("{"), text.rfind("}")
        return SuggestionData.model_validate_json(text[start : end + 1])
    except (APIError, ValidationError) as error:
        # Only the type: the message can have the text of the supplier
        print(f"The suggestion failed: {type(error).__name__}")
        raise SuggestionError from error
