"""What triage_ticket does today. This suite is fixed: nobody changes it in a refactor.

It looks at the program from outside: the requests that it sends, the result that it
returns and the lines of the log. It doesn't know which functions there are inside.
"""

import asyncio
import json
from types import SimpleNamespace
from typing import cast
from unittest.mock import Mock

import pytest
from openai import APIConnectionError, APITimeoutError, AsyncOpenAI

import call_log
import triage
from config import Settings
from models import Ticket
from prompt_files import Prompt

SETTINGS = Settings(
    api_key="not-a-key",
    base_url="http://localhost",
    model="test-model",
    price_input=1,
    price_output=2,
)
PROMPT = Prompt("triage_test", "Classify the ticket")
TICKET = Ticket(id="KLV-1", text="Where is my blue parcel?")
VALID = json.dumps(
    {
        "category": "DELIVERY",
        "priority": "MEDIUM",
        "summary": "Asks for a parcel",
        "next_action": "Check the tracking",
    }
)
INVALID = '{"category": "PARCELS"}'
ONE_CALL = 0.0002  # 100 tokens at 1 dollar and 50 at 2, per million
WAIT = 0.03


class FakeClient:
    """Answer with the prepared answers, and keep a copy of each request."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.requests = []
        self.active = 0
        self.most_active = 0
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self.create))

    async def create(self, **request):
        self.requests.append(json.loads(json.dumps(request)))
        answer = self.answers[min(len(self.requests), len(self.answers)) - 1]
        self.active += 1
        self.most_active = max(self.most_active, self.active)
        await asyncio.sleep(WAIT)
        self.active -= 1
        if isinstance(answer, Exception):
            raise answer
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=answer))],
            usage=SimpleNamespace(prompt_tokens=100, completion_tokens=50),
        )


def timeout():
    return APITimeoutError(Mock(headers={}))


@pytest.fixture
def log(monkeypatch, tmp_path):
    """Send the log to an empty folder, and return a function that reads it."""
    path = tmp_path / "logs" / "triage.jsonl"
    monkeypatch.setattr(call_log, "LOG_PATH", path)

    def read():
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text("utf-8").splitlines()]

    return read


async def run(client):
    return await triage.triage_ticket(
        cast(AsyncOpenAI, client), SETTINGS, PROMPT, TICKET
    )


@pytest.mark.asyncio
async def test_a_valid_answer_needs_one_call(log):
    client = FakeClient(VALID)
    result = await run(client)
    assert (result.ticket_id, result.status, result.attempts) == ("KLV-1", "valid", 1)
    assert result.triage is not None and result.triage.category == "DELIVERY"
    assert result.cost == pytest.approx(ONE_CALL)
    [request] = client.requests
    assert request["model"] == "test-model"
    assert request["messages"] == [
        {"role": "system", "content": "Classify the ticket"},
        {"role": "user", "content": "Where is my blue parcel?"},
    ]


@pytest.mark.asyncio
async def test_the_model_receives_its_mistake_in_the_next_attempt(log):
    client = FakeClient(INVALID, VALID)
    result = await run(client)
    assert (result.status, result.attempts) == ("valid", 2)
    first, second = [request["messages"] for request in client.requests]
    assert second[:2] == first
    assert second[2] == {"role": "assistant", "content": INVALID}
    assert second[3]["role"] == "user"
    assert "category" in second[3]["content"]
    assert "{error}" not in second[3]["content"]


@pytest.mark.asyncio
async def test_after_three_invalid_answers_a_person_reviews_it(log):
    client = FakeClient(INVALID)
    result = await run(client)
    assert (result.status, result.triage, result.attempts) == ("needs_review", None, 3)
    assert [len(request["messages"]) for request in client.requests] == [2, 4, 6]


@pytest.mark.asyncio
async def test_after_a_timeout_it_repeats_the_same_request(log):
    client = FakeClient(timeout(), VALID)
    result = await run(client)
    assert (result.status, result.attempts) == ("valid", 2)
    assert client.requests[0] == client.requests[1]


@pytest.mark.asyncio
async def test_three_timeouts_cost_nothing_and_a_person_reviews_it(log):
    result = await run(FakeClient(timeout()))
    assert (result.status, result.attempts, result.cost) == ("needs_review", 3, 0)


@pytest.mark.asyncio
async def test_another_error_is_not_hidden(log):
    client = FakeClient(APIConnectionError(request=Mock(headers={})))
    with pytest.raises(APIConnectionError):
        await run(client)
    assert len(client.requests) == 1


@pytest.mark.asyncio
async def test_the_cost_and_the_time_are_the_sum_of_all_the_attempts(log):
    result = await run(FakeClient(INVALID, timeout(), VALID))
    assert result.cost == pytest.approx(ONE_CALL * 2)
    assert result.seconds >= WAIT * 2.5, "An attempt isn't in the total"


@pytest.mark.asyncio
async def test_there_is_one_line_in_the_log_for_each_attempt(log):
    await run(FakeClient(INVALID, timeout(), VALID))
    rows = log()
    assert [row["result"] for row in rows] == ["invalid", "timeout", "valid"]
    assert [row["attempt"] for row in rows] == [1, 2, 3]
    for row in rows:
        assert row["ticket_id"] == "KLV-1"
        assert row["prompt_version"] == "triage_test"
        assert row["model"] == "test-model"


@pytest.mark.asyncio
async def test_the_log_has_the_tokens_and_the_cost_of_each_answer(log):
    await run(FakeClient(INVALID, timeout(), VALID))
    invalid, without_answer, valid = log()
    for row in (invalid, valid):
        assert (row["input_tokens"], row["output_tokens"]) == (100, 50)
        assert row["cost"] == pytest.approx(ONE_CALL)
        assert 0 < row["seconds"] < 10
    assert "cost" not in without_answer


@pytest.mark.asyncio
async def test_the_log_never_has_the_text_of_the_ticket(log):
    await run(FakeClient(INVALID, VALID))
    assert "blue parcel" not in str(log())
    assert "PARCELS" not in str(log())


@pytest.mark.asyncio
async def test_the_batch_keeps_the_order_with_three_calls_at_the_same_time(log):
    client = FakeClient(VALID)
    tickets = [Ticket(id=f"KLV-{number}", text="Hello") for number in range(7)]
    results = await triage.triage_batch(
        cast(AsyncOpenAI, client), SETTINGS, PROMPT, tickets
    )
    assert [result.ticket_id for result in results] == [t.id for t in tickets]
    assert client.most_active == 3
