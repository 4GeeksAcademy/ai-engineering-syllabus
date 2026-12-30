"""Acceptance tests of R11: a draft that promises a refund goes to a person.

They don't call the model. If one is wrong, a person changes it, not the agent.
"""

import json
from types import SimpleNamespace

import pytest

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

PROMISES = [
    "We're sorry about the mug. We will refund the full price today.",
    "Your refund is on its way.",
    "You'll get your money back in 5 days.",
    "We have processed the refund that you asked for.",
    "Sentimos lo de la taza. Te reembolsaremos el importe completo.",
    "Ya hemos hecho el reembolso.",
    "Te devolveremos el dinero en 5 días.",
]
MENTIONS = [
    "We understand that you asked for a refund. Could you send us a photo?",
    "Our team will check if you can have a refund.",
    "We can't confirm a refund yet.",
    "Entendemos que has pedido un reembolso. ¿Nos envías una foto?",
    "Vamos a comprobar si te corresponde un reembolso.",
    "We'll look for your parcel today.",
]


@pytest.fixture
def write_draft(monkeypatch):
    """Return a function that gives the result of a draft with the text you choose."""
    log = []

    async def write(text):
        async def fake_ask(client, name, messages):
            data = {"language": "English", "text": text, "missing_info": []}
            return Answer(json.dumps(data), 100, 50)

        monkeypatch.setattr(replies, "ask", fake_ask)
        monkeypatch.setattr(replies, "log_call", lambda **row: log.append(row))
        triage = TicketTriage(
            category="RETURN",
            priority="MEDIUM",
            summary="A mug arrived broken",
            next_action="Check the photo",
        )
        triaged = TriageResult(
            ticket_id="KLV-1",
            status="valid",
            triage=triage,
            attempts=1,
            cost=0,
            seconds=0,
        )
        [result] = await replies.draft_batch(
            create_client(SETTINGS),
            SETTINGS,
            PROMPT,
            [Ticket(id="KLV-1", text="My mug is broken")],
            [triaged],
        )
        return SimpleNamespace(result=result, log=log)

    return write


@pytest.mark.asyncio
@pytest.mark.parametrize("text", PROMISES)
async def test_r11_a_promise_goes_to_a_person_with_the_reason(write_draft, text):
    result = (await write_draft(text)).result
    assert result.status == "needs_person"
    assert result.draft is None
    assert "refund" in (result.reason or "").lower()


@pytest.mark.asyncio
@pytest.mark.parametrize("text", MENTIONS)
async def test_r11_a_text_without_a_promise_is_still_a_draft(write_draft, text):
    result = (await write_draft(text)).result
    assert result.status == "draft"
    assert result.draft is not None and result.draft.text == text


@pytest.mark.asyncio
async def test_r11_the_call_is_paid_and_logged_without_the_text(write_draft):
    written = await write_draft(PROMISES[0])
    assert written.result.cost == pytest.approx(0.00015)
    [row] = written.log
    assert row["cost"] == pytest.approx(0.00015)
    assert "full price" not in str(row)
