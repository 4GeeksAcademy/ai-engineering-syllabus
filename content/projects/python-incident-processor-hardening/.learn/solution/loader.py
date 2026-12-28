"""Read the input files and separate the rows that are broken."""

import csv
from pathlib import Path

import yaml

COLUMNS = [
    "ticket_id",
    "date",
    "client_company",
    "category",
    "description",
    "agent_id",
    "status",
    "customer_email",
    "satisfaction_score",
]
RULES = [
    "valid_categories",
    "valid_statuses",
    "min_description_length",
    "score_range",
    "alerts",
]


class InputError(Exception):
    """The program can't continue with the files it received."""


def find_damage(row: dict) -> str | None:
    """Return why the row can't be read, or None if it is complete."""
    if None in row:
        return "too_many_columns"
    if None in row.values():
        return "missing_columns"
    if any("\ufffd" in value for value in row.values()):
        return "invalid_encoding"
    return None


def safe_ticket_id(row: dict) -> str | None:
    """Return the ID only if it looks like one. A broken row can have an email here."""
    ticket_id = row["ticket_id"]
    if ticket_id.startswith("KLV-") and ticket_id[4:].isdigit():
        return ticket_id
    return None


def load_rows(path: Path) -> tuple[list[dict], list[dict]]:
    """Return the complete rows, and the line, ID and reason of the broken ones."""
    rows = []
    skipped = []
    try:
        with open(path, encoding="utf-8", errors="replace", newline="") as file:
            reader = csv.DictReader(file)
            header = reader.fieldnames or []
            missing = [column for column in COLUMNS if column not in header]
            if missing:
                raise InputError(f"{path.name} has no column: {', '.join(missing)}")
            for row in reader:
                reason = find_damage(row)
                if reason is None:
                    rows.append(row)
                else:
                    skipped.append(
                        {
                            "line": reader.line_num,
                            "ticket_id": safe_ticket_id(row),
                            "reason": reason,
                        }
                    )
    except FileNotFoundError as error:
        raise InputError(f"File not found: {path.name}") from error
    return rows, skipped


def load_rules(path: Path) -> dict:
    """Return the rules of the YAML file."""
    try:
        with open(path, encoding="utf-8") as file:
            rules = yaml.safe_load(file) or {}
    except FileNotFoundError as error:
        raise InputError(f"File not found: {path.name}") from error
    missing = [name for name in RULES if name not in rules]
    if missing:
        raise InputError(f"{path.name} has no rule: {', '.join(missing)}")
    return rules
