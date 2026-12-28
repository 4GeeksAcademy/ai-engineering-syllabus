# Digital Wallet Domain Model in Python - Reference Solution

Four modules and one data file that cover every requirement in the project README, using only functions, modules, collections, files, classes, type hints and dataclasses:

- [`models.py`](./models.py): the four classes and the operations
- [`loader.py`](./loader.py): from JSON to objects
- [`display.py`](./display.py): balances, transactions and history
- [`main.py`](./main.py): run the operations of the file
- [`data/wallet.json`](./data/wallet.json): example data

Copy the files to a project created from `python-hello` and run `uv run main.py`.

## Class diagram

Students can use AI to write the Mermaid code. Evaluate the model it shows, not who wrote the syntax.

```mermaid
classDiagram
    class User {
      +str id
      +str name
      +str country
    }
    class Wallet {
      +User owner
      +list~Account~ accounts
      +int transaction_count
      +next_id() str
      +deposit() Transaction
      +withdraw() Transaction
      +transfer() Transaction
    }
    class Account {
      +str id
      +str currency
      +int balance_cents
      +list~Transaction~ transactions
      +can_pay() bool
    }
    class Transaction {
      +str id
      +str date
      +str type
      +int amount_cents
      +str currency
      +str|None source
      +str|None destination
      +str status
    }
    Wallet "1" --> "1" User : owner
    Wallet "1" --> "1..*" Account : accounts
    Account "1..*" --> "0..*" Transaction : transactions
```

A transaction can be in one history or in two, because a completed transfer appears in both accounts.

## Key decisions

- **`Wallet` runs the operations.** A transfer involves two accounts, so it doesn't belong to only one of them. The wallet also gives each transaction its number.
- **`can_pay` checks the amount and the balance together.** Withdrawing and transferring share this rule.
- **The checks come before any change.** A failed operation can't leave one account changed and the other one not.
- **Failed operations return a transaction**, like the rest. `try/except` is outside the scope of this project.
- **Cents are `int`.** They are divided by 100 only when they are shown.
- **`field(default_factory=list)`** gives each account its own history.

## Expected results

| Operation | Status | Why |
| --------- | ------ | --- |
| Deposit 150.25 EUR | `completed` | |
| Withdraw 45.00 USD | `completed` | |
| Transfer 200.00 EUR | `completed` | It appears in both histories |
| Withdraw 999.00 USD | `failed` | Not enough balance |
| Transfer 10.00 from EUR to USD | `failed` | Different currencies |
| Deposit 0.00 EUR | `failed` | The amount is zero |

Final balances: 450.25 EUR, 320.50 EUR and 155.00 USD.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| `ValueError: mutable default` | `= []` in a dataclass field |
| `TypeError: non-default argument` | A field without a default value comes after one that has it |
| A negative withdrawal adds money | Only the balance is checked, not the amount |
| The failed operations are missing | The method ends before recording the transaction |
| The total in EUR changes after a transfer | Only one of the two balances was updated |

## Reviewing a different solution

Accept operations written as functions that receive the accounts, a wallet that finds accounts by ID, or lists of transactions kept in the wallet, as long as the diagram matches the code and each account can show its own history.
