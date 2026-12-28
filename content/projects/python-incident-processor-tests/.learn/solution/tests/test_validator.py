"""One case for each reason, and the values at the limits."""

import pytest

from validator import find_problems, split_rows


def test_a_correct_row_has_no_problems(row, rules):
    assert find_problems(row, rules) == []


@pytest.mark.parametrize(
    "field, value, problem",
    [
        ("client_company", "", "missing_client_company"),
        ("category", "REFUND", "invalid_category"),
        ("description", "Help", "invalid_description"),
        ("agent_id", "AGT-7", "invalid_agent_id"),
        ("agent_id", "AGT-XX", "invalid_agent_id"),
        ("status", "PENDING", "invalid_status"),
        ("customer_email", "ana.example.com", "invalid_email"),
        ("satisfaction_score", "", "missing_score"),
        ("satisfaction_score", "0", "invalid_score"),
        ("satisfaction_score", "6", "invalid_score"),
        ("satisfaction_score", "4.5", "invalid_score"),
    ],
)
def test_each_problem_has_its_reason(row, rules, field, value, problem):
    row[field] = value
    assert find_problems(row, rules) == [problem]


@pytest.mark.parametrize("score", ["1", "5"])
def test_the_limits_of_the_score_are_valid(row, rules, score):
    row["satisfaction_score"] = score
    assert find_problems(row, rules) == []


def test_a_description_with_the_minimum_length_is_valid(row, rules):
    row["description"] = "Hello"
    assert find_problems(row, rules) == []


def test_an_open_ticket_can_have_no_score(row, rules):
    row.update(status="OPEN", satisfaction_score="")
    assert find_problems(row, rules) == []


def test_a_row_can_have_two_problems(row, rules):
    row.update(client_company="", agent_id="7")
    assert find_problems(row, rules) == ["missing_client_company", "invalid_agent_id"]


def test_split_rows_cleans_the_valid_ones(row, rules):
    valid, invalid = split_rows([row, row | {"category": ""}], rules)
    assert len(valid) == 1
    assert valid[0]["satisfaction_score"] == 4
    assert "customer_email" not in valid[0]
    assert invalid == [{"ticket_id": "KLV-000001", "problems": ["invalid_category"]}]
