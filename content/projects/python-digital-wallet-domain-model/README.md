# Digital Wallet Domain Model in Python

<!-- hide -->

By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

[![build by developers](https://img.shields.io/badge/build_by-Developers-blue)](https://4geeks.com)
[![4Geeks Academy](https://img.shields.io/twitter/follow/4geeksacademy?style=social&logo=x)](https://x.com/4geeksacademy)

_Estas instrucciones están [disponibles en español](./README.es.md)._

**Before you start**: 📗 [Read the instructions](https://4geeks.com/lesson/how-to-start-a-project) on how to start a coding project.

> We need you! These exercises are built and maintained collaboratively by people like you. If you find a bug 🐞 or a typo, please contribute and/or report it.

<!-- endhide -->

---

## 🎯 Your challenge

Kite is a new app for people who work with clients in several countries. Each person has a **wallet** with several **accounts**, one or more for each currency, and can move money between them. The company has the screens designed, but nobody has decided how the program will represent the money, the accounts and the transactions.

Omar, who leads the project, asks you for that first version:

> "Before the code, I want a **diagram**: which classes there are, what data they keep and how they are related. If the diagram is wrong, the code will be too.
>
> Then I want the classes in Python and a small program that loads one customer from a **JSON file** and runs a few operations: **deposit, withdraw and transfer** between accounts of the same customer.
>
> Every operation is recorded, also the ones that fail. If the balance isn't enough, or the amount is zero or negative, no money moves, but I want to see the attempt in the history as `failed`. Converting between currencies comes later: for now, a transfer between different currencies **fails** too.
>
> In our last project we used decimal numbers for the money and cents went missing. Here, **always store cents as whole numbers**: `50000` is 500.00."

### What Omar will see

With the example data, your program must show exactly this:

```text
=== Wallet of Ana Torres ===

Opening balances
ACC-EUR-1    500.00 EUR
ACC-EUR-2    120.50 EUR
ACC-USD-1    200.00 USD

Operations
TX-0001 2026-03-02 deposit     150.25 EUR  completed
TX-0002 2026-03-03 withdrawal   45.00 USD  completed
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0004 2026-03-05 withdrawal  999.00 USD  failed
TX-0005 2026-03-06 transfer     10.00 EUR  failed
TX-0006 2026-03-07 deposit       0.00 EUR  failed

Final balances
ACC-EUR-1    450.25 EUR
ACC-EUR-2    320.50 EUR
ACC-USD-1    155.00 USD

History of ACC-EUR-1
TX-0001 2026-03-02 deposit     150.25 EUR  completed
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0006 2026-03-07 deposit       0.00 EUR  failed

History of ACC-EUR-2
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0005 2026-03-06 transfer     10.00 EUR  failed

History of ACC-USD-1
TX-0002 2026-03-03 withdrawal   45.00 USD  completed
TX-0004 2026-03-05 withdrawal  999.00 USD  failed
```

Omar meets the team on Monday. If the model is clear, everybody will build on it.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Create a folder called `data` and, inside it, the file `wallet.json`:

   ```json
   {
     "user": { "id": "USR-01", "name": "Ana Torres", "country": "ES" },
     "accounts": [
       { "id": "ACC-EUR-1", "currency": "EUR", "balance_cents": 50000 },
       { "id": "ACC-EUR-2", "currency": "EUR", "balance_cents": 12050 },
       { "id": "ACC-USD-1", "currency": "USD", "balance_cents": 20000 }
     ],
     "operations": [
       { "type": "deposit", "date": "2026-03-02", "to": "ACC-EUR-1", "amount_cents": 15025 },
       { "type": "withdrawal", "date": "2026-03-03", "from": "ACC-USD-1", "amount_cents": 4500 },
       { "type": "transfer", "date": "2026-03-04", "from": "ACC-EUR-1", "to": "ACC-EUR-2", "amount_cents": 20000 },
       { "type": "withdrawal", "date": "2026-03-05", "from": "ACC-USD-1", "amount_cents": 99900 },
       { "type": "transfer", "date": "2026-03-06", "from": "ACC-EUR-2", "to": "ACC-USD-1", "amount_cents": 1000 },
       { "type": "deposit", "date": "2026-03-07", "to": "ACC-EUR-1", "amount_cents": 0 }
     ]
   }
   ```

4. Create `loader.py`:

   ```python
   import json
   from pathlib import Path


   def load_data(path: Path) -> dict:
       with open(path, encoding="utf-8") as file:
           return json.load(file)
   ```

5. Open `main.py` and replace its content with this code:

   ```python
   from pathlib import Path

   from loader import load_data

   BASE = Path(__file__).parent

   data = load_data(BASE / "data" / "wallet.json")

   print(f"=== Wallet of {data['user']['name']} ===")
   ```

6. Run it from the terminal, in the project folder. It already works: it loads the file and shows the name of the customer.

   ```bash
   uv run main.py
   ```

   ```text
   === Wallet of Ana Torres ===
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

### The rules of the model

- A **user** has an ID, a name and a country.
- A **wallet** belongs to one user and has one or more accounts. It runs the operations and numbers the transactions: `TX-0001`, `TX-0002`...
- An **account** has an ID, one currency, a balance in cents and its history of transactions.
- A **transaction** has an ID, a date, a type (`deposit`, `withdrawal` or `transfer`), an amount in cents, a currency, the source account, the destination account and a status (`completed` or `failed`). A deposit has no source, and a withdrawal has no destination.

| Operation | It fails when |
| --------- | ------------- |
| Deposit | The amount is zero or negative |
| Withdrawal | The amount is zero or negative, or there isn't enough balance |
| Transfer | The same as a withdrawal, or the currencies are different, or it is the same account |

A completed transfer appears in the history of both accounts. A failed one appears only in the source account.

Work in stages. Each one leaves you with something you can check before you continue.

### Stage 1: The diagram

- [ ] Draw a class diagram with the four classes, their data with types, their main methods and the relationships between them
- [ ] Write it in the `README.md` of your repository with Mermaid. GitHub draws it for you

You decide the classes, their data and their relationships. For the Mermaid code you can get help from AI, because learning its syntax isn't part of this project. Then check that the diagram says what you decided.

This is how you write a diagram with two classes, for a different problem:

````markdown
```mermaid
classDiagram
    class Library {
      +str name
      +list~Book~ books
      +add_book() None
    }
    class Book {
      +str title
      +int pages
    }
    Library "1" --> "0..*" Book : books
```
````

`"1" --> "0..*"` means that one library has zero or more books.

**Expected result:** GitHub shows four boxes connected with lines.

### Stage 2: The classes

- [ ] Create `models.py` with the four classes as dataclasses. All the fields have a type
- [ ] A new account starts with a balance of 0 and an empty history

An empty list can't be a default value in a dataclass, because all the objects would share the same list. Write it like this, and each object will have its own:

```python
from dataclasses import dataclass, field


@dataclass
class Library:
    name: str
    books: list[str] = field(default_factory=list)
```

**Expected output** when you try your class in a separate file:

```python
from models import Account

first = Account("ACC-1", "EUR")
second = Account("ACC-2", "EUR", 5000)
print(first)
print(second)
print(first.transactions is second.transactions)
```

```text
Account(id='ACC-1', currency='EUR', balance_cents=0, transactions=[])
Account(id='ACC-2', currency='EUR', balance_cents=5000, transactions=[])
False
```

### Stage 3: Load the JSON

- [ ] Add a function to `loader.py` that turns the data into objects and returns a `Wallet`
- [ ] Create `display.py` with a function that turns cents into text, such as `500.00 EUR`, and another one that shows the balances

**Expected output:**

```text
=== Wallet of Ana Torres ===

Opening balances
ACC-EUR-1    500.00 EUR
ACC-EUR-2    120.50 EUR
ACC-USD-1    200.00 USD
```

### Stage 4: The operations

- [ ] Add the methods `deposit`, `withdraw` and `transfer`. Each one checks the rules, changes the balances only if they are met, and always records and returns the transaction
- [ ] Run the operations of the JSON file in order and show each one
- [ ] Show the final balances and the history of each account

**Expected output:** the complete session shown in the challenge.

### Check your work

- [ ] Add up all the EUR balances before and after a transfer. The total must be the same
- [ ] Try a transfer to the same account and a withdrawal of a negative amount. Both fail and no balance changes
- [ ] Withdraw the exact balance of an account. It works, and the balance is 0
- [ ] Compare your diagram with your code. If something changed on the way, update the diagram

⚠️ **IMPORTANT:** Use only what you have learned so far: functions, modules, collections, files, classes, type hints and dataclasses. The dates are text and they come in the data.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning. The Mermaid diagram is the exception: AI can write it for you.

> Note: Every function and method needs types in its parameters and in its return value. If it returns nothing, write `-> None`.
>
> Note: The fields without a default value go first in a dataclass.

---

## ✅ What We Will Evaluate

- [ ] The README of the repository has a class diagram, and it matches the code
- [ ] The program runs with `uv run main.py` and shows the expected output
- [ ] The four classes are dataclasses, and all the fields have types
- [ ] All the functions and methods have types in their parameters and return value
- [ ] The money is stored in cents, as whole numbers
- [ ] An operation that fails changes no balance and is recorded as `failed`
- [ ] A transfer doesn't change the total money of its currency
- [ ] Each account has its own history

> Note: Converting between currencies is not part of this project.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that your four Python files, `data/wallet.json` and the `README.md` with your diagram are there.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add digital wallet domain model"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
