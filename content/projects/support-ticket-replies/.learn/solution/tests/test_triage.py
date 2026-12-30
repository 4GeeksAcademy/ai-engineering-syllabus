"""Reading answers and comparing versions."""

import pytest
from pydantic import ValidationError

from checks import score_case
from compare import changes, table
from triage import read_answer

GOOD = (
    '{"category": "RETURN", "priority": "LOW", '
    '"summary": "Asks for a return", "next_action": "Send the label"}'
)


@pytest.mark.parametrize(
    "text", [GOOD, f"```json\n{GOOD}\n```", f"Sure! {GOOD} Anything else?"]
)
def test_valid_answers(text):
    assert read_answer(text).category == "RETURN"


@pytest.mark.parametrize(
    "text",
    [
        "",
        "I can't help you with that.",
        GOOD[:40],
        GOOD.replace("RETURN", "Refund"),
        GOOD.replace("LOW", "low"),
    ],
)
def test_invalid_answers(text):
    with pytest.raises(ValidationError):
        read_answer(text)


def test_compare_says_what_was_fixed_and_what_was_broken(case, make_result):
    right = score_case(case, make_result())
    wrong = score_case(case, make_result(priority="HIGH"))
    one, two = (
        wrong.model_copy(update={"id": "A"}),
        right.model_copy(update={"id": "B"}),
    )
    three, four = (
        right.model_copy(update={"id": "A"}),
        wrong.model_copy(update={"id": "B"}),
    )
    assert changes([one, two], [three, four]) == (["A"], ["B"])


def test_table_counts_right_answers(case, make_result):
    right = score_case(case, make_result())
    wrong = score_case(case, make_result(priority="HIGH"))
    result = table(["v1", "v2"], [[right, wrong], [right, right]])
    assert "| Priority | 1/2 | 2/2 |" in result
    assert "| Total cost | $0.002000 | $0.002000 |" in result
