from pathlib import Path

from display import show_balances, show_history, show_transaction
from loader import build_wallet, load_data
from models import Account, Transaction, Wallet

BASE = Path(__file__).parent


def run_operation(wallet: Wallet, accounts: dict[str, Account], operation: dict) -> Transaction:
    amount = operation["amount_cents"]
    date = operation["date"]
    if operation["type"] == "deposit":
        return wallet.deposit(accounts[operation["to"]], amount, date)
    if operation["type"] == "withdrawal":
        return wallet.withdraw(accounts[operation["from"]], amount, date)
    return wallet.transfer(accounts[operation["from"]], accounts[operation["to"]], amount, date)


data = load_data(BASE / "data" / "wallet.json")
wallet = build_wallet(data)
accounts = {account.id: account for account in wallet.accounts}

print(f"=== Wallet of {wallet.owner.name} ===")
show_balances("Opening balances", wallet.accounts)

print()
print("Operations")
for operation in data["operations"]:
    show_transaction(run_operation(wallet, accounts, operation))

show_balances("Final balances", wallet.accounts)
for account in wallet.accounts:
    show_history(account)
