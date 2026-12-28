"""Find out the team of each agent in the agent directory."""

import asyncio
import logging

import httpx

from fetcher import fetch_all
from models import FetchResult

API_URL = "http://127.0.0.1:8000"
UNKNOWN = "Unknown"


async def ask_directory(agent_ids: list[str]) -> list[FetchResult]:
    """Ask the directory for all the agents."""
    async with httpx.AsyncClient(base_url=API_URL) as client:
        return await fetch_all(client, agent_ids)


def fetch_teams(agent_ids: list[str], logger: logging.Logger) -> dict[str, str]:
    """Return the team of each agent. The agents without an answer are not included."""
    try:
        results = asyncio.run(ask_directory(agent_ids))
    except httpx.ConnectError:
        logger.error("directory_unavailable", extra={"agents": len(agent_ids)})
        return {}
    teams = {}
    for result in results:
        if result.team is None:
            logger.warning(
                "agent_timeout",
                extra={
                    "agent_id": result.agent_id,
                    "seconds": round(result.seconds, 1),
                },
            )
        else:
            teams[result.agent_id] = result.team
    return teams


def count_open_by_team(records: list[dict], teams: dict[str, str]) -> dict[str, int]:
    """Count the open tickets of each team, in alphabetical order."""
    counts: dict[str, int] = {}
    for record in records:
        if record["status"] == "OPEN":
            team = teams.get(record["agent_id"], UNKNOWN)
            counts[team] = counts.get(team, 0) + 1
    return dict(sorted(counts.items()))
