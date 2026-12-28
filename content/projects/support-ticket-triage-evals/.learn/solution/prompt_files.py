"""Read the prompts. Their text never lives in Python."""

from dataclasses import dataclass
from pathlib import Path

PROMPTS_FOLDER = Path(__file__).parent / "prompts"


@dataclass
class Prompt:
    """The text of a prompt and the version that goes to the log."""

    version: str
    text: str


def load_prompt(version: str) -> Prompt:
    """Read a prompt by its version, for example triage_v1."""
    path = PROMPTS_FOLDER / f"{version}.md"
    return Prompt(version, path.read_text(encoding="utf-8"))
