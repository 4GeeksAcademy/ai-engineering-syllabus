"""Settings of the program. The key only lives in .env."""

import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

REQUIRED = [
    "GEEKS_LLM_API_KEY",
    "LLM_BASE_URL",
    "LLM_MODEL",
    "PRICE_INPUT",
    "PRICE_OUTPUT",
]


@dataclass
class Settings:
    """Everything that changes from one computer to another."""

    api_key: str = field(repr=False)
    base_url: str
    model: str
    price_input: float
    price_output: float


def load_settings() -> Settings:
    """Read the settings from .env, and explain which ones are missing."""
    load_dotenv()
    missing = [name for name in REQUIRED if not os.getenv(name)]
    if missing:
        raise ValueError(
            f"Complete these values in your .env file: {', '.join(missing)}"
        )
    return Settings(
        api_key=os.environ["GEEKS_LLM_API_KEY"],
        base_url=os.environ["LLM_BASE_URL"],
        model=os.environ["LLM_MODEL"],
        price_input=float(os.environ["PRICE_INPUT"]),
        price_output=float(os.environ["PRICE_OUTPUT"]),
    )
