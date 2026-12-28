import asyncio
from time import perf_counter

import httpx

from models import FetchResult

TIMEOUT = 2


async def fetch_agent(client: httpx.AsyncClient, agent_id: str) -> FetchResult:
    start = perf_counter()
    try:
        response = await client.get(f"/agents/{agent_id}", timeout=TIMEOUT)
    except httpx.TimeoutException:
        return FetchResult(agent_id, None, None, perf_counter() - start, True)
    agent = response.json()
    return FetchResult(agent_id, agent["name"], agent["team"], perf_counter() - start, False)


async def fetch_one_by_one(client: httpx.AsyncClient, agent_ids: list[str]) -> list[FetchResult]:
    results = []
    for agent_id in agent_ids:
        results.append(await fetch_agent(client, agent_id))
    return results


async def fetch_all(client: httpx.AsyncClient, agent_ids: list[str], limit: int = 5) -> list[FetchResult]:
    semaphore = asyncio.Semaphore(limit)

    async def fetch_with_limit(agent_id: str) -> FetchResult:
        async with semaphore:
            return await fetch_agent(client, agent_id)

    return await asyncio.gather(*[fetch_with_limit(agent_id) for agent_id in agent_ids])
