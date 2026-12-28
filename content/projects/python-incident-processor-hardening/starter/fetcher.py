"""Ask the agent directory for many agents at the same time."""

import asyncio
from time import perf_counter

import httpx

from models import FetchResult

TIMEOUT = 2


async def fetch_agent(client: httpx.AsyncClient, agent_id: str) -> FetchResult:
    """Ask for one agent. If it takes too long, return a result without a team."""
    start = perf_counter()
    try:
        response = await client.get(f"/agents/{agent_id}", timeout=TIMEOUT)
    except httpx.TimeoutException:
        return FetchResult(agent_id, None, None, perf_counter() - start, True)
    agent = response.json()
    seconds = perf_counter() - start
    return FetchResult(agent_id, agent["name"], agent["team"], seconds, False)


async def fetch_all(
    client: httpx.AsyncClient, agent_ids: list[str], limit: int = 5
) -> list[FetchResult]:
    """Ask for all the agents, up to `limit` at the same time, and keep the order."""
    semaphore = asyncio.Semaphore(limit)

    async def fetch_with_limit(agent_id: str) -> FetchResult:
        async with semaphore:
            return await fetch_agent(client, agent_id)

    return await asyncio.gather(*[fetch_with_limit(agent_id) for agent_id in agent_ids])
