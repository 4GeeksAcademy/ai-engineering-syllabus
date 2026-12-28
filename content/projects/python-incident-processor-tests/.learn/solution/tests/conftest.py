"""Data that several tests share."""

import pytest

HEADER = (
    "ticket_id,date,client_company,category,description,"
    "agent_id,status,customer_email,satisfaction_score"
)
GOOD_ROW = (
    "KLV-000001,2026-10-01,Luna Shoes,RETURN,Return label does not open,"
    "AGT-01,CLOSED,ana@example.com,4"
)


@pytest.fixture
def rules():
    """Return small rules, with limits that are easy to check by hand."""
    return {
        "valid_categories": ["RETURN", "BILLING"],
        "valid_statuses": ["OPEN", "CLOSED"],
        "min_description_length": 5,
        "score_range": {"min": 1, "max": 5},
        "alerts": {"min_average_score": 4.0, "max_open_tickets": 1},
    }


@pytest.fixture
def row():
    """Return a valid row. Each test changes only what it needs."""
    return dict(zip(HEADER.split(","), GOOD_ROW.split(","), strict=True))


@pytest.fixture
def write_csv(tmp_path):
    """Return a function that writes a CSV file and gives its path."""

    def write(*lines, header=HEADER, encoding="utf-8"):
        path = tmp_path / "incidents.csv"
        path.write_text("\n".join([header, *lines]) + "\n", encoding=encoding)
        return path

    return write
