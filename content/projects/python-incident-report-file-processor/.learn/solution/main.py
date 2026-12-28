from pathlib import Path

from loader import load_rows, load_rules
from report import build_summary
from validator import split_rows
from writer import write_json

BASE = Path(__file__).parent

rows = load_rows(BASE / "data" / "incidents-nexova.csv")
rules = load_rules(BASE / "config" / "rules.yaml")
valid, invalid = split_rows(rows, rules)
summary = build_summary(valid, invalid, rules)
write_json(BASE / "output" / "summary.json", summary)
write_json(BASE / "output" / "incidents_clean.json", valid)

print("=== Incident Report Processor ===")
print(f"Records read: {summary['total_records']}")
print(f"Valid: {summary['valid_records']}")
print(f"Invalid: {summary['invalid_records']}")
for record in invalid:
    print(f"- {record['ticket_id']}: {', '.join(record['problems'])}")
print()
print(f"Alerts: {len(summary['alerts'])}")
for alert in summary["alerts"]:
    print(f"- {alert}")
print()
print("Files saved in output: summary.json, incidents_clean.json")
