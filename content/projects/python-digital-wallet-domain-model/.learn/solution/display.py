from models import Account, Transaction


def format_money(cents: int, currency: str) -> str:
    return f"{cents / 100:.2f} {currency}"


def show_balances(title: str, accounts: list[Account]) -> None:
    print()
    print(title)
    for account in accounts:
        print(f"{account.id:<10} {format_money(account.balance_cents, account.currency):>12}")


def show_transaction(transaction: Transaction) -> None:
    amount = format_money(transaction.amount_cents, transaction.currency)
    print(f"{transaction.id} {transaction.date} {transaction.type:<10} {amount:>11}  {transaction.status}")


def show_history(account: Account) -> None:
    print()
    print(f"History of {account.id}")
    for transaction in account.transactions:
        show_transaction(transaction)
