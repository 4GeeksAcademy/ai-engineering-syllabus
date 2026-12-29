"""Read and save the files of data/."""

import json
from datetime import date
from pathlib import Path

from models import Bike, BikeStatus, Loan

DATA_FOLDER = Path(__file__).parent / "data"


def load_bikes() -> list[Bike]:
    """Read all the bikes."""
    rows = json.loads((DATA_FOLDER / "bikes.json").read_text(encoding="utf-8"))
    return [Bike(**{**row, "status": BikeStatus(row["status"])}) for row in rows]


def load_loans() -> list[Loan]:
    """Read all the loans, with their dates as date objects."""
    rows = json.loads((DATA_FOLDER / "loans.json").read_text(encoding="utf-8"))
    return [
        Loan(
            **{
                **row,
                "start_date": date.fromisoformat(row["start_date"]),
                "due_date": date.fromisoformat(row["due_date"]),
            }
        )
        for row in rows
    ]
