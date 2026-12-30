"""The golden set must be complete, and must not be inside the prompts."""

from collections import Counter

import pytest

from evaluate import load_golden
from prompt_files import PROMPTS_FOLDER

CASES = load_golden()


FIRST_CASES = {f"KLV-G{number:02}" for number in range(1, 11)}


def test_the_first_ten_cases_are_still_there():
    assert FIRST_CASES <= {case.id for case in CASES}


def test_the_cases_are_different():
    assert len({case.id for case in CASES}) == len(CASES)
    assert len({case.text for case in CASES}) == len(CASES)


def test_there_are_cases_of_each_type():
    types = Counter(case.type for case in CASES)
    assert types["normal"] >= 4
    assert types["edge"] >= 3
    assert types["tricky"] >= 3


@pytest.mark.parametrize("case", CASES, ids=lambda case: case.id)
def test_case_is_not_an_example_in_a_prompt(case):
    for path in PROMPTS_FOLDER.glob("*.md"):
        assert case.text not in path.read_text(encoding="utf-8"), (
            f"{case.id} is inside {path.name}"
        )
