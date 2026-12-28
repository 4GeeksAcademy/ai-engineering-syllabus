"""Count, calculate the average and find the alerts."""

from validator import REASONS


def count_reasons(invalid: list[dict]) -> dict[str, int]:
    """Count how many times each problem appears."""
    counts = {reason: 0 for reason in REASONS}
    for record in invalid:
        for problem in record["problems"]:
            counts[problem] += 1
    return counts


def count_by(records: list[dict], field: str, allowed_values: list[str]) -> dict:
    """Count the records with each value of a field."""
    counts = {value: 0 for value in allowed_values}
    for record in records:
        counts[record[field]] += 1
    return counts


def average_score(records: list[dict]) -> float | None:
    """Return the average of the records that have a score, or None."""
    scores = [
        record["satisfaction_score"]
        for record in records
        if record["satisfaction_score"] is not None
    ]
    if not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def find_alerts(average: float | None, open_tickets: int, limits: dict) -> list[str]:
    """Compare the results with the limits."""
    alerts = []
    minimum = limits["min_average_score"]
    maximum = limits["max_open_tickets"]
    if average is not None and average < minimum:
        alerts.append(f"Average score {average} is below the minimum of {minimum}")
    if open_tickets > maximum:
        alerts.append(f"{open_tickets} open tickets, over the maximum of {maximum}")
    return alerts


def build_summary(valid: list[dict], invalid: list[dict], rules: dict) -> dict:
    """Put together the content of summary.json."""
    by_status = count_by(valid, "status", rules["valid_statuses"])
    average = average_score(valid)
    return {
        "total_records": len(valid) + len(invalid),
        "valid_records": len(valid),
        "invalid_records": len(invalid),
        "invalid_by_reason": count_reasons(invalid),
        "by_category": count_by(valid, "category", rules["valid_categories"]),
        "by_status": by_status,
        "average_score": average,
        "alerts": find_alerts(average, by_status.get("OPEN", 0), rules["alerts"]),
    }
