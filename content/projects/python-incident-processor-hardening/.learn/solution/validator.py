"""Find the problems of each row and clean the valid ones."""

REASONS = [
    "missing_client_company",
    "invalid_category",
    "invalid_description",
    "invalid_agent_id",
    "invalid_status",
    "invalid_email",
    "missing_score",
    "invalid_score",
]


def is_valid_agent_id(agent_id: str) -> bool:
    """Check that the ID is AGT- followed by two digits."""
    return len(agent_id) == 6 and agent_id.startswith("AGT-") and agent_id[4:].isdigit()


def is_valid_score(score: str, score_range: dict) -> bool:
    """Check that the score is a whole number in the range."""
    return score.isdigit() and score_range["min"] <= int(score) <= score_range["max"]


def find_problems(row: dict, rules: dict) -> list[str]:
    """Return the problems of the row. An empty list means that it is valid."""
    score = row["satisfaction_score"]
    problems = []
    if row["client_company"] == "":
        problems.append("missing_client_company")
    if row["category"] not in rules["valid_categories"]:
        problems.append("invalid_category")
    if len(row["description"]) < rules["min_description_length"]:
        problems.append("invalid_description")
    if not is_valid_agent_id(row["agent_id"]):
        problems.append("invalid_agent_id")
    if row["status"] not in rules["valid_statuses"]:
        problems.append("invalid_status")
    if "@" not in row["customer_email"]:
        problems.append("invalid_email")
    if row["status"] == "CLOSED" and score == "":
        problems.append("missing_score")
    if score != "" and not is_valid_score(score, rules["score_range"]):
        problems.append("invalid_score")
    return problems


def clean_record(row: dict) -> dict:
    """Return the row without the email and with the score as a number."""
    score = None
    if row["satisfaction_score"] != "":
        score = int(row["satisfaction_score"])
    return {
        "ticket_id": row["ticket_id"],
        "date": row["date"],
        "client_company": row["client_company"],
        "category": row["category"],
        "description": row["description"],
        "agent_id": row["agent_id"],
        "status": row["status"],
        "satisfaction_score": score,
    }


def split_rows(rows: list[dict], rules: dict) -> tuple[list[dict], list[dict]]:
    """Separate the valid records from the invalid ones."""
    valid = []
    invalid = []
    for row in rows:
        problems = find_problems(row, rules)
        if problems:
            invalid.append({"ticket_id": row["ticket_id"], "problems": problems})
        else:
            valid.append(clean_record(row))
    return valid, invalid
