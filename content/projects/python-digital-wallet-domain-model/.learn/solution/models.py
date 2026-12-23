from dataclasses import dataclass, field


@dataclass
class User:
    id: str
    name: str
    country: str


@dataclass
class Transaction:
    id: str
    date: str
    type: str
    amount_cents: int
    currency: str
    source: str | None
    destination: str | None
    status: str


@dataclass
class Account:
    id: str
    currency: str
    balance_cents: int = 0
    transactions: list[Transaction] = field(default_factory=list)

    def can_pay(self, amount_cents: int) -> bool:
        return 0 < amount_cents <= self.balance_cents


@dataclass
class Wallet:
    owner: User
    accounts: list[Account] = field(default_factory=list)
    transaction_count: int = 0

    def next_id(self) -> str:
        self.transaction_count += 1
        return f"TX-{self.transaction_count:04d}"

    def deposit(self, account: Account, amount_cents: int, date: str) -> Transaction:
        status = "failed"
        if amount_cents > 0:
            account.balance_cents += amount_cents
            status = "completed"
        transaction = Transaction(
            self.next_id(), date, "deposit", amount_cents, account.currency, None, account.id, status
        )
        account.transactions.append(transaction)
        return transaction

    def withdraw(self, account: Account, amount_cents: int, date: str) -> Transaction:
        status = "failed"
        if account.can_pay(amount_cents):
            account.balance_cents -= amount_cents
            status = "completed"
        transaction = Transaction(
            self.next_id(), date, "withdrawal", amount_cents, account.currency, account.id, None, status
        )
        account.transactions.append(transaction)
        return transaction

    def transfer(self, source: Account, destination: Account, amount_cents: int, date: str) -> Transaction:
        status = "failed"
        same_currency = source.currency == destination.currency
        if same_currency and source.id != destination.id and source.can_pay(amount_cents):
            source.balance_cents -= amount_cents
            destination.balance_cents += amount_cents
            status = "completed"
        transaction = Transaction(
            self.next_id(), date, "transfer", amount_cents, source.currency, source.id, destination.id, status
        )
        source.transactions.append(transaction)
        if status == "completed":
            destination.transactions.append(transaction)
        return transaction
