from validator import REASONS


def count_reasons(invalid):
    counts = {reason: 0 for reason in REASONS}
    for record in invalid:
        for problem in record["problems"]:
            counts[problem] += 1
    return counts


def count_by(records, field, allowed_values):
    counts = {value: 0 for value in allowed_values}
    for record in records:
        counts[record[field]] += 1
    return counts


def average_score(records):
    scores = [record["satisfaction_score"] for record in records if record["satisfaction_score"] is not None]
    if not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def find_alerts(average, open_tickets, limits):
    alerts = []
    minimum = limits["min_average_score"]
    maximum = limits["max_open_tickets"]
    if average is not None and average < minimum:
        alerts.append(f"Average score {average} is below the minimum of {minimum}")
    if open_tickets > maximum:
        alerts.append(f"{open_tickets} open tickets, over the maximum of {maximum}")
    return alerts


def build_summary(valid, invalid, rules):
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
