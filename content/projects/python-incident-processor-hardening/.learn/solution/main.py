"""Read the incidents of the month, check them and write the summary."""

import sys
from pathlib import Path

from loader import InputError, load_rows, load_rules
from log_setup import setup_logging
from report import build_summary
from teams import count_open_by_team, fetch_teams
from validator import split_rows
from writer import write_json

BASE = Path(__file__).parent
DEFAULT_FILE = BASE / "data" / "incidents-kelvia.csv"


def show_report(
    summary: dict, invalid: list[dict], skipped: list[dict], by_team: dict[str, int]
) -> None:
    """Show the result on the screen."""
    print(f"Records read: {summary['total_records'] + len(skipped)}")
    print(f"Skipped: {len(skipped)}")
    for row in skipped:
        print(f"- line {row['line']}, {row['ticket_id'] or 'no ID'}: {row['reason']}")
    print(f"Valid: {summary['valid_records']}")
    print(f"Invalid: {summary['invalid_records']}")
    for record in invalid:
        print(f"- {record['ticket_id']}: {', '.join(record['problems'])}")
    print()
    print(f"Alerts: {len(summary['alerts'])}")
    for alert in summary["alerts"]:
        print(f"- {alert}")
    print()
    print("Open tickets by team:")
    for team, amount in by_team.items():
        print(f"- {team}: {amount}")


def main() -> int:
    """Run the program. Return 0 if it finished, or 1 if it couldn't."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    logger = setup_logging(BASE / "logs" / "processor.log")
    logger.info("run_started", extra={"file": path.name})
    print("=== Incident Report Processor ===")
    try:
        rules = load_rules(BASE / "config" / "rules.yaml")
        rows, skipped = load_rows(path)
        if not rows:
            raise InputError(f"{path.name} has no records to process")
    except InputError as error:
        logger.error("run_stopped", extra={"reason": str(error)})
        print(f"Error: {error}")
        return 1

    for row in skipped:
        logger.warning("row_skipped", extra=row)
    valid, invalid = split_rows(rows, rules)
    summary = build_summary(valid, invalid, rules)
    write_json(BASE / "output" / "summary.json", summary)
    write_json(BASE / "output" / "incidents_clean.json", valid)

    open_agents = {row["agent_id"] for row in valid if row["status"] == "OPEN"}
    teams = fetch_teams(sorted(open_agents), logger)
    show_report(summary, invalid, skipped, count_open_by_team(valid, teams))
    logger.info(
        "run_finished",
        extra={"valid": len(valid), "invalid": len(invalid), "skipped": len(skipped)},
    )
    print()
    print("Files saved in output: summary.json, incidents_clean.json")
    print("Details in logs/processor.log")
    return 0


if __name__ == "__main__":
    sys.exit(main())
