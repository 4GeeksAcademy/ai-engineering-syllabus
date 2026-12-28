"""The directory is simulated: these tests never open a connection."""

import httpx
import pytest

from fetcher import fetch_agent, fetch_all
from teams import count_open_by_team

ANSWER = {"agent_id": "AGT-01", "name": "Ana Ruiz", "team": "Returns"}


def answer(request):
    """Return the agent that was asked for, except AGT-06, which never answers."""
    agent_id = request.url.path.split("/")[-1]
    if agent_id == "AGT-06":
        raise httpx.ReadTimeout("Too slow", request=request)
    return httpx.Response(200, json=ANSWER | {"agent_id": agent_id})


def fake_client():
    return httpx.AsyncClient(
        base_url="http://test", transport=httpx.MockTransport(answer)
    )


@pytest.mark.asyncio
async def test_an_answer_becomes_a_result():
    async with fake_client() as client:
        result = await fetch_agent(client, "AGT-01")
    assert (result.name, result.team) == ("Ana Ruiz", "Returns")
    assert result.timed_out is False


@pytest.mark.asyncio
async def test_a_timeout_does_not_lose_the_others():
    async with fake_client() as client:
        results = await fetch_all(client, ["AGT-01", "AGT-06", "AGT-02"])
    assert [result.agent_id for result in results] == ["AGT-01", "AGT-06", "AGT-02"]
    assert [result.timed_out for result in results] == [False, True, False]


def test_tickets_without_a_team_are_unknown():
    records = [
        {"agent_id": "AGT-01", "status": "OPEN"},
        {"agent_id": "AGT-06", "status": "OPEN"},
        {"agent_id": "AGT-01", "status": "CLOSED"},
    ]
    assert count_open_by_team(records, {"AGT-01": "Returns"}) == {
        "Returns": 1,
        "Unknown": 1,
    }
