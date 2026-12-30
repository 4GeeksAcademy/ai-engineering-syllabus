"""Run the golden set with one prompt: uv run evaluate.py triage_v1."""

import asyncio
import json
import sys
from pathlib import Path

from openai import APIError

from checks import CaseScore, GoldenCase, score_case
from client import create_client
from config import load_settings
from models import Ticket
from prompt_files import load_prompt
from triage import triage_batch

BASE = Path(__file__).parent
GOLDEN_PATH = BASE / "data" / "golden_set.json"
EVALS_FOLDER = BASE / "evals"


def load_golden() -> list[GoldenCase]:
    """Read all the cases."""
    return [
        GoldenCase.model_validate(row)
        for row in json.loads(GOLDEN_PATH.read_text(encoding="utf-8"))
    ]


def show(scores: list[CaseScore], cases: list[GoldenCase]) -> None:
    """Show each case, with the expected answer next to what was wrong."""
    for score, case in zip(scores, cases):
        category = (
            "ok"
            if score.category_right
            else f"{score.category}, expected {case.category}"
        )
        priority = (
            "ok"
            if score.priority_right
            else f"{score.priority}, expected {case.priority}"
        )
        print(
            f"{score.id} | {score.type} | category: {category} | priority: {priority}"
        )


def main() -> int:
    """Evaluate one version and save its scores."""
    if len(sys.argv) != 2:
        print("Usage: uv run evaluate.py triage_v1")
        return 1
    try:
        settings = load_settings()
        prompt = load_prompt(sys.argv[1])
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    except FileNotFoundError:
        print(f"Error: prompts/{sys.argv[1]}.md doesn't exist.")
        return 1

    cases = load_golden()
    tickets = [Ticket(id=case.id, text=case.text) for case in cases]
    print(f"=== Evaluating {prompt.version} with {settings.model} ===")
    try:
        results = asyncio.run(
            triage_batch(create_client(settings), settings, prompt, tickets)
        )
    except APIError as error:
        print(f"Error: {type(error).__name__}. Nothing was saved.")
        return 1

    scores = [score_case(case, result) for case, result in zip(cases, results)]
    show(scores, cases)
    EVALS_FOLDER.mkdir(exist_ok=True)
    data = {
        "prompt": prompt.version,
        "model": settings.model,
        "scores": [score.model_dump() for score in scores],
    }
    path = EVALS_FOLDER / f"{prompt.version}.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Saved in evals/{path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
