"""The data that the program accepts and returns."""

from typing import Literal

from pydantic import BaseModel, Field


class Ticket(BaseModel):
    """A ticket as it arrives."""

    id: str
    text: str = Field(min_length=1)


class TicketTriage(BaseModel):
    """What the model has to answer."""

    category: Literal["DELIVERY", "RETURN", "BILLING", "TECHNICAL", "COMPLAINT"]
    priority: Literal["LOW", "MEDIUM", "HIGH"]
    summary: str = Field(min_length=1, max_length=200)
    next_action: str = Field(min_length=1, max_length=200)


class TriageResult(BaseModel):
    """The result of one ticket, valid or not."""

    ticket_id: str
    status: Literal["valid", "needs_review"]
    triage: TicketTriage | None = None
    attempts: int
    cost: float
    seconds: float


class ReplyDraft(BaseModel):
    """What the model has to answer when it writes a reply."""

    language: str = Field(min_length=2, max_length=30)
    text: str = Field(min_length=1, max_length=900)
    missing_info: list[str]


class DraftResult(BaseModel):
    """The draft of one ticket, or the reason why a person has to write it."""

    ticket_id: str
    priority: Literal["LOW", "MEDIUM", "HIGH"] | None
    status: Literal["draft", "needs_person"]
    draft: ReplyDraft | None = None
    reason: str | None = None
    cost: float = 0
    seconds: float = 0
