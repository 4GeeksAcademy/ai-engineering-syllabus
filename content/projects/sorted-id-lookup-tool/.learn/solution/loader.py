import json


def load_records(path):
    with open(path, encoding="utf-8") as file:
        records = json.load(file)
    return sorted(records, key=lambda record: record["ticket_id"])
