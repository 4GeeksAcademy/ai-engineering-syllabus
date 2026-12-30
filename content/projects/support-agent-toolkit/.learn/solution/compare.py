"""Compare two saved evaluations: uv run compare.py triage_v1 triage_v2."""

import json
import sys
from pathlib import Path
from statistics import median

from checks import CaseScore

EVALS_FOLDER = Path(__file__).parent / "evals"


def load_scores(version: str) -> list[CaseScore]:
    """Read the saved scores of one version."""
    data = json.loads((EVALS_FOLDER / f"{version}.json").read_text(encoding="utf-8"))
    return [CaseScore.model_validate(row) for row in data["scores"]]


def is_right(score: CaseScore) -> bool:
    """Return True when both the category and the priority are right."""
    return score.category_right and score.priority_right


def table(names: list[str], versions: list[list[CaseScore]]) -> str:
    """Build a Markdown table with one column for each version."""
    size = len(versions[0])
    rows = {
        "Valid": [f"{sum(s.valid for s in scores)}/{size}" for scores in versions],
        "Category": [
            f"{sum(s.category_right for s in scores)}/{size}" for scores in versions
        ],
        "Priority": [
            f"{sum(s.priority_right for s in scores)}/{size}" for scores in versions
        ],
        "Total cost": [f"${sum(s.cost for s in scores):.6f}" for scores in versions],
        "Median latency": [
            f"{median(s.seconds for s in scores):.2f} s" for scores in versions
        ],
    }
    lines = [f"| | {' | '.join(names)} |", "| --- |" + " --- |" * len(names)]
    lines += [f"| {name} | {' | '.join(values)} |" for name, values in rows.items()]
    return "\n".join(lines)


def changes(
    before: list[CaseScore], after: list[CaseScore]
) -> tuple[list[str], list[str]]:
    """Return the cases that the second version fixed, and the ones that it broke."""
    pairs = list(zip(before, after))
    fixed = [old.id for old, new in pairs if is_right(new) and not is_right(old)]
    broken = [old.id for old, new in pairs if is_right(old) and not is_right(new)]
    return fixed, broken


def main() -> int:
    """Show the table and the cases that changed."""
    names = sys.argv[1:]
    if len(names) != 2:
        print("Usage: uv run compare.py triage_v1 triage_v2")
        return 1
    try:
        before, after = [load_scores(name) for name in names]
    except FileNotFoundError as error:
        print(
            f"Error: {Path(error.filename).name} doesn't exist. Run evaluate.py first."
        )
        return 1
    print(table(names, [before, after]))
    fixed, broken = changes(before, after)
    print(f"\nFixed: {', '.join(fixed) or 'none'}")
    print(f"Broken: {', '.join(broken) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
