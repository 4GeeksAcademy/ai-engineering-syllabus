import csv

import yaml


def load_rows(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def load_rules(path):
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)
