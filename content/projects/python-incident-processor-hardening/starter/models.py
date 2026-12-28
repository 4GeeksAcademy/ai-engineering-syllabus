"""Data that the agent directory returns."""

from dataclasses import dataclass


@dataclass
class FetchResult:
    """One answer of the directory. After a timeout, name and team are None."""

    agent_id: str
    name: str | None
    team: str | None
    seconds: float
    timed_out: bool
