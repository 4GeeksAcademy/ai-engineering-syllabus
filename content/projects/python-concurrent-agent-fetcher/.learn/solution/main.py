import asyncio
from time import perf_counter

import httpx

from fetcher import TIMEOUT, fetch_all, fetch_one_by_one
from models import FetchResult

API_URL = "http://127.0.0.1:8000"
AGENT_IDS = [f"AGT-{number:02d}" for number in range(1, 21)]
LIMIT = 5


def show_results(results: list[FetchResult]) -> None:
    for result in results:
        if result.timed_out:
            print(f"{result.agent_id} | no answer after {TIMEOUT} s")
        else:
            print(f"{result.agent_id} | {result.name} | {result.team}")
    missing = [result.agent_id for result in results if result.timed_out]
    print()
    print(f"Answered: {len(results) - len(missing)} of {len(results)}")
    print(f"No answer: {', '.join(missing)}")


async def main() -> None:
    print("=== Agent Directory ===")
    async with httpx.AsyncClient(base_url=API_URL) as client:
        start = perf_counter()
        await fetch_one_by_one(client, AGENT_IDS)
        slow_time = perf_counter() - start

        start = perf_counter()
        results = await fetch_all(client, AGENT_IDS, LIMIT)
        fast_time = perf_counter() - start

    show_results(results)
    print()
    print(f"One by one: {slow_time:.1f} s")
    print(f"Up to {LIMIT} at the same time: {fast_time:.1f} s")
    print(f"{slow_time / fast_time:.1f} times faster")


asyncio.run(main())
