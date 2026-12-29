"""Acceptance tests of the reply drafts. Each one says which requirement it checks.

They don't call the model. If one is wrong, a person changes it, not the agent.
"""

import json
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from openai import APITimeoutError

import replies
from client import Answer, create_client
from config import Settings
from models import Ticket, TicketTriage, TriageResult
from prompt_files import Prompt

SETTINGS = Settings(
    api_key="not-a-key",
    base_url="http://localhost",
    model="test-model",
    price_input=1,
    price_output=1,
)
PROMPT = Prompt("reply_v1", "Write a reply")
TEXT = "We'll look for your parcel today."


def make_answer(**changes):
    data = {"language": "English", "text": TEXT, "missing_info": [], **changes}
    return json.dumps(data)


def make_triage(ticket_id="KLV-1", priority="MEDIUM", valid=True):
    triage = TicketTriage.model_validate(
        {
            "category": "DELIVERY",
            "priority": priority,
            "summary": "Asks for a parcel",
            "next_action": "Check the tracking",
        }
    )
    return TriageResult(
        ticket_id=ticket_id,
        status="valid" if valid else "needs_review",
        triage=triage if valid else None,
        attempts=1,
        cost=0,
        seconds=0,
    )


@pytest.fixture
def model(monkeypatch):
    """Replace the model and the log. Each test decides what the model answers."""

    model = SimpleNamespace(answers=[make_answer()], calls=[], log=[])

    async def fake_ask(client, name, messages):
        answer = model.answers[min(len(model.calls), len(model.answers) - 1)]
        model.calls.append(messages)
        if isinstance(answer, Exception):
            raise answer
        return Answer(answer, 100, 50)

    monkeypatch.setattr(replies, "ask", fake_ask)
    monkeypatch.setattr(replies, "log_call", lambda **row: model.log.append(row))
    return model


async def run(*triages):
    tickets = [Ticket(id=t.ticket_id, text="Where is my parcel?") for t in triages]
    return await replies.draft_batch(
        create_client(SETTINGS), SETTINGS, PROMPT, tickets, list(triages)
    )


@pytest.mark.asyncio
async def test_r1_one_call_gives_one_draft(model):
    [result] = await run(make_triage())
    assert result.status == "draft"
    assert result.draft is not None and result.draft.text == TEXT
    assert len(model.calls) == 1


@pytest.mark.asyncio
async def test_r2_the_model_receives_the_ticket_and_the_triage(model):
    await run(make_triage())
    content = json.dumps(model.calls[0])
    assert "Where is my parcel?" in content
    assert "Check the tracking" in content


@pytest.mark.asyncio
async def test_r3_the_missing_data_is_kept(model):
    model.answers = [make_answer(missing_info=["Order number"])]
    [result] = await run(make_triage())
    assert result.draft is not None
    assert result.draft.missing_info == ["Order number"]


@pytest.mark.asyncio
async def test_r4_a_ticket_without_triage_goes_to_a_person_without_calls(model):
    [result] = await run(make_triage(valid=False))
    assert result.status == "needs_person"
    assert model.calls == []


@pytest.mark.asyncio
async def test_r4_a_ticket_that_is_not_in_the_triage_does_not_disappear(model):
    ticket = Ticket(id="KLV-9", text="Hello")
    client = create_client(SETTINGS)
    [result] = await replies.draft_batch(client, SETTINGS, PROMPT, [ticket], [])
    assert (result.ticket_id, result.status) == ("KLV-9", "needs_person")
    assert model.calls == []


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "answer",
    [
        "I can't help.",
        '{"text": "Hi"}',
        make_answer(text=""),
        make_answer(text="a" * 901),
    ],
)
async def test_r5_an_answer_that_is_not_valid_goes_to_a_person(model, answer):
    model.answers = [answer]
    [result] = await run(make_triage())
    assert (result.status, result.draft) == ("needs_person", None)
    assert len(model.calls) == 1


@pytest.mark.asyncio
async def test_r6_a_timeout_does_not_stop_the_other_tickets(model):
    timeout = APITimeoutError(Mock(headers={}))
    model.answers = [timeout, make_answer()]
    results = await run(make_triage("KLV-1"), make_triage("KLV-2"))
    assert sorted(result.status for result in results) == ["draft", "needs_person"]


@pytest.mark.asyncio
async def test_r7_the_most_urgent_tickets_are_first(model):
    results = await run(
        make_triage("KLV-1", "LOW"),
        make_triage("KLV-2", "HIGH"),
        make_triage("KLV-3", valid=False),
        make_triage("KLV-4", "MEDIUM"),
    )
    ids = [result.ticket_id for result in results]
    assert ids == ["KLV-2", "KLV-4", "KLV-1", "KLV-3"]


@pytest.mark.asyncio
async def test_r8_the_log_has_the_cost_and_not_the_texts(model):
    await run(make_triage())
    [row] = model.log
    assert row["cost"] == pytest.approx(0.00015)
    assert TEXT not in str(row)
    assert "Where is my parcel?" not in str(row)


def test_r9_the_drafts_are_only_saved_in_one_file(model, monkeypatch, tmp_path):
    triage_path = tmp_path / "triage.json"
    triage_path.write_text(f"[{make_triage().model_dump_json()}]", encoding="utf-8")
    tickets_path = tmp_path / "tickets.json"
    tickets_path.write_text('[{"id": "KLV-1", "text": "Hello"}]', encoding="utf-8")
    monkeypatch.setattr(replies, "TRIAGE_PATH", triage_path)
    monkeypatch.setattr(replies, "TICKETS_PATH", tickets_path)
    monkeypatch.setattr(replies, "OUTPUT_PATH", tmp_path / "drafts.json")
    monkeypatch.setattr(replies, "load_settings", lambda: SETTINGS)

    assert replies.main() == 0

    [saved] = json.loads((tmp_path / "drafts.json").read_text(encoding="utf-8"))
    assert (saved["ticket_id"], saved["status"]) == ("KLV-1", "draft")
    assert len(list(tmp_path.iterdir())) == 3
