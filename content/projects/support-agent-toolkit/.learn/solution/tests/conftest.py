"""Data that several tests need."""

import pytest

from checks import GoldenCase
from models import TicketTriage, TriageResult


@pytest.fixture
def case():
    return GoldenCase(
        id="KLV-X01",
        type="normal",
        text="Where is my order?",
        category="DELIVERY",
        priority="MEDIUM",
    )


@pytest.fixture
def make_result():
    """Return a function that creates a result. Each test changes only what it needs."""

    def make(**changes):
        data = {
            "category": "DELIVERY",
            "priority": "MEDIUM",
            "summary": "Asks for an order",
            "next_action": "Check the tracking",
        }
        triage = TicketTriage.model_validate({**data, **changes})
        return TriageResult(
            ticket_id="KLV-X01",
            status="valid",
            triage=triage,
            attempts=1,
            cost=0.001,
            seconds=0.5,
        )

    return make
