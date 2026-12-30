"""One line of JSON for each call to the model."""

import json
from datetime import datetime
from pathlib import Path

LOG_PATH = Path(__file__).parent / "logs" / "triage.jsonl"


def log_call(**fields: object) -> None:
    """Add one line to the log. Never pass the text of a ticket or the key."""
    LOG_PATH.parent.mkdir(exist_ok=True)
    line = {"time": datetime.now().isoformat(timespec="seconds"), **fields}
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(json.dumps(line) + "\n")
