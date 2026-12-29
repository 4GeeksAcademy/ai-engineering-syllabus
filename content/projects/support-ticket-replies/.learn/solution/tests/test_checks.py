"""The checks, with saved answers. No test here calls a model."""

import pytest

from checks import score_case
from models import TriageResult


def test_right_answer(case, make_result):
    score = score_case(case, make_result())
    assert (score.valid, score.private, score.category_right, score.priority_right) == (
        True,
        True,
        True,
        True,
    )


@pytest.mark.parametrize(
    "changes, wrong",
    [
        ({"category": "RETURN"}, "category_right"),
        ({"priority": "HIGH"}, "priority_right"),
        ({"summary": "Write to eva@example.com"}, "private"),
        ({"next_action": "Write to eva@example.com"}, "private"),
    ],
)
def test_each_check_fails_alone(case, make_result, changes, wrong):
    score = score_case(case, make_result(**changes))
    failed = [
        name
        for name in ("valid", "private", "category_right", "priority_right")
        if not getattr(score, name)
    ]
    assert failed == [wrong]


def test_ticket_without_a_valid_answer_gets_everything_wrong(case):
    result = TriageResult(
        ticket_id="KLV-X01", status="needs_review", attempts=3, cost=0.003, seconds=2
    )
    score = score_case(case, result)
    assert not (
        score.valid or score.private or score.category_right or score.priority_right
    )
    assert score.cost == 0.003
