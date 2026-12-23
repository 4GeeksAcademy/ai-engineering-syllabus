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


def is_valid_agent_id(agent_id):
    return len(agent_id) == 6 and agent_id.startswith("AGT-") and agent_id[4:].isdigit()


def is_valid_score(score, score_range):
    return score.isdigit() and score_range["min"] <= int(score) <= score_range["max"]


def find_problems(row, rules):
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


def clean_record(row):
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


def split_rows(rows, rules):
    valid = []
    invalid = []
    for row in rows:
        problems = find_problems(row, rules)
        if problems:
            invalid.append({"ticket_id": row["ticket_id"], "problems": problems})
        else:
            valid.append(clean_record(row))
    return valid, invalid
