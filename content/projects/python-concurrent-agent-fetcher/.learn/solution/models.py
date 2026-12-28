from dataclasses import dataclass


@dataclass
class FetchResult:
    agent_id: str
    name: str | None
    team: str | None
    seconds: float
    timed_out: bool
