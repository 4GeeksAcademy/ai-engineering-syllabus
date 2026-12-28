"""Counts, average and alerts, with numbers that can be checked by hand."""

import pytest

from report import average_score, build_summary, find_alerts

LIMITS = {"min_average_score": 4.0, "max_open_tickets": 1}


def record(status, score):
    return {"category": "RETURN", "status": status, "satisfaction_score": score}


def test_the_average_ignores_tickets_without_a_score():
    records = [record("CLOSED", 5), record("CLOSED", 2), record("OPEN", None)]
    assert average_score(records) == 3.5


def test_without_scores_there_is_no_average():
    assert average_score([record("OPEN", None)]) is None


@pytest.mark.parametrize(
    "average, open_tickets, amount",
    [(4.0, 1, 0), (3.99, 1, 1), (4.0, 2, 1), (3.99, 2, 2), (None, 0, 0)],
)
def test_alerts_start_after_the_limit(average, open_tickets, amount):
    assert len(find_alerts(average, open_tickets, LIMITS)) == amount


def test_the_summary_adds_up(rules):
    valid = [record("CLOSED", 5), record("OPEN", None)]
    invalid = [{"ticket_id": "KLV-000003", "problems": ["invalid_email"]}]
    summary = build_summary(valid, invalid, rules)
    assert summary["total_records"] == 3
    assert summary["valid_records"] == 2
    assert summary["by_status"] == {"OPEN": 1, "CLOSED": 1}
    assert summary["by_category"] == {"RETURN": 2, "BILLING": 0}
    assert summary["invalid_by_reason"]["invalid_email"] == 1
