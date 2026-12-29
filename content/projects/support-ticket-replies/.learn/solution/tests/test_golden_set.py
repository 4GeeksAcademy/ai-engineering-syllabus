"""The golden set must be complete, and must not be inside the prompts."""

from collections import Counter

import pytest

from evaluate import load_golden
from prompt_files import PROMPTS_FOLDER

CASES = load_golden()


def test_ten_different_cases():
    assert len(CASES) == 10
    assert len({case.id for case in CASES}) == 10
    assert Counter(case.type for case in CASES) == {"normal": 4, "edge": 3, "tricky": 3}


@pytest.mark.parametrize("case", CASES, ids=lambda case: case.id)
def test_case_is_not_an_example_in_a_prompt(case):
    for path in PROMPTS_FOLDER.glob("*.md"):
        assert case.text not in path.read_text(encoding="utf-8"), (
            f"{case.id} is inside {path.name}"
        )
