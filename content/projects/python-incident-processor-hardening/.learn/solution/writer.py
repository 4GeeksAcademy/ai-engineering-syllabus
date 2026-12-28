"""Save the results."""

import json
from pathlib import Path


def write_json(path: Path, data: dict | list) -> None:
    """Save the data as JSON. Create the folder if it doesn't exist."""
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
