import json
from pathlib import Path

from models import Account, User, Wallet


def load_data(path: Path) -> dict:
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def build_wallet(data: dict) -> Wallet:
    user = data["user"]
    owner = User(user["id"], user["name"], user["country"])
    accounts = [Account(item["id"], item["currency"], item["balance_cents"]) for item in data["accounts"]]
    return Wallet(owner, accounts)
