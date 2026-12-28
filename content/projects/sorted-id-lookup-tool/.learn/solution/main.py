from pathlib import Path

from benchmark import show_benchmark
from loader import load_records
from search import binary_search

BASE = Path(__file__).parent


def show_record(record):
    print(
        f"{record['ticket_id']} | {record['date']} | {record['client_company']} | "
        f"{record['category']} | {record['status']}"
    )
    print(record["description"])


records = load_records(BASE / "data" / "incidents_clean.json")
ids = [record["ticket_id"] for record in records]

print("=== Ticket Lookup ===")
print(f"Records loaded: {len(records)}")
print()
ticket_id = input("Ticket ID (or exit): ").upper()
while ticket_id != "EXIT":
    position = binary_search(ids, ticket_id)
    if position == -1:
        print(f"{ticket_id} not found.")
    else:
        show_record(records[position])
    print()
    ticket_id = input("Ticket ID (or exit): ").upper()

print()
show_benchmark()
