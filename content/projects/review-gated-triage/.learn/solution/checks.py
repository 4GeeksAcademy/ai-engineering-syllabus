"""Checks that always give the same result. They don't call any model."""

from typing import Literal

from pydantic import BaseModel

from models import TicketTriage, TriageResult


class GoldenCase(BaseModel):
    """A ticket with the answer that a person decided."""

    id: str
    type: Literal["normal", "edge", "tricky"]
    text: str
    category: Literal["DELIVERY", "RETURN", "BILLING", "TECHNICAL", "COMPLAINT"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]


class CaseScore(BaseModel):
    """What was right in one case, and what it cost."""

    id: str
    type: str
    valid: bool
    private: bool
    category_right: bool
    priority_right: bool
    category: str | None
    priority: str | None
    cost: float
    seconds: float


def is_private(triage: TicketTriage) -> bool:
    """Check that the texts don't contain an email address."""
    return "@" not in triage.summary + triage.next_action


def score_case(case: GoldenCase, result: TriageResult) -> CaseScore:
    """Compare one result with the expected answer. Not valid means all wrong."""
    triage = result.triage
    return CaseScore(
        id=case.id,
        type=case.type,
        valid=triage is not None,
        private=triage is not None and is_private(triage),
        category_right=triage is not None and triage.category == case.category,
        priority_right=triage is not None and triage.priority == case.priority,
        category=triage.category if triage else None,
        priority=triage.priority if triage else None,
        cost=result.cost,
        seconds=result.seconds,
    )
