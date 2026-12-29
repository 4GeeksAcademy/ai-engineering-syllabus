# Report

> Example of a finished report. The names of the people aren't real, and the answers of the agent were written as an example.

## 1. What I found

| Good or bad | What it does | Where |
| ----------- | ------------ | ----- |
| Good | The loans receive the date, so the tests can choose it | `loans.py`, `days_late` |
| Good | The prices are integers in cents | `models.py`, `day_price_cents` |
| Good | The status is a `BikeStatus`, not a loose text | `models.py`, `BikeStatus` |
| Good | Only one module knows how to read the data | `storage.py` |
| Good | The error says which bike and why | `loans.py`, `LoanError` |
| Good | The tests create their own data | `tests/test_loans.py`, `make_loan` |
| Bad | It opens a data file without `storage.py` | `report.py`, line 10 |
| Bad | It hides any error and returns 0. The key is `start_date`, not `start`, and nobody noticed | `report.py`, line 13 |
| Bad | The fee is a loose 150, in two places | `prices.py`, line 6, and `messages.py`, line 11 |
| Bad | The name `calc` and the parameters `a`, `b` and `c` don't say anything | `prices.py`, line 4 |
| Bad | It shows the phone of the member | `messages.py`, line 17 |
| Bad | The program decides who receives a reminder in the module that shows the results | `main.py`, line 28 |

**What I didn't accept from the agent:** it said that `loans.py` saves the loans in the file. I opened it, and it doesn't save anything: it only creates the `Loan`.

## 2. My eight rules

| Rule | It comes from | What to look for |
| ---- | ------------- | ---------------- |
| Amounts are integers in cents, and their names end in `_cents` | `models.py` | A price with a decimal point, or a name without `_cents` |
| The status of a bike is a `BikeStatus` | `models.py` | `"AVAILABLE"`, `"ON_LOAN"` or `"IN_REPAIR"` in quotes |
| Only `storage.py` opens the files of `data/` | `storage.py` and `report.py` | `open(` or `read_text(` in another module |
| Never use `except Exception` to return a normal value | `report.py` | `except Exception` |
| Never show or save the phone of a member | `messages.py` | `member_phone` inside a text |
| An amount with a meaning is a constant in `prices.py` | `prices.py` and `messages.py` | A loose number, such as `150` |
| A public function has a name that says what it calculates, and type hints | `prices.py` | `def` with parameters of one letter |
| The decisions about loans are in `loans.py` | `main.py` | An `if` about loans in `main.py` |

## 3. From 40 to 12

| Reason | Rules that I removed |
| ------ | -------------------- |
| Repeated | 9, 20, 24, 31, 36 |
| Vague | 1, 2, 5, 7, 14, 17, 22, 26, 28, 30, 34, 39 |
| Personal | 4, 12, 16, 33 |
| Contradictory | 8, 18 |
| False | 25, 37: there is no `db/` and no `sms_client.py` |
| A tool does it | 10, 13, 27, 32 |
| Everybody knows it | 15, 40 |

**The two contradictions**

- 3 (cents) and 8 (euros with decimals): 3 stays, because `day_price_cents` is an `int` in `models.py`.
- 11 (receive `today`) and 18 (call `date.today()`): 11 stays, because `days_late` receives it in `loans.py`, and the tests use it.

## 4. The review of another person

Reviewed by Noa, with `change.diff`:

| Rule | Result | Proof |
| ---- | ------ | ----- |
| 1. Cents | met | `LOST_BIKE_CENTS = 25000` |
| 2. `storage.py` | not met | `open("data/bikes.json")` in `report.py` |
| 3. `today` | not met | `if loan.due_date < date.today()` |
| 4. `BikeStatus` | not met | `row["status"] == "IN_REPAIR"` |
| 5. `LoanError` | met | `raise LoanError(...)` with the bike and the reason |
| 6. Hidden errors | met | The new lines don't have any `except` |
| 7. Phone | met | The message only uses the name |
| 8. Amounts | not met | `show_price(150)` |
| 9. Names and types | met | `extend_loan`, `extension_message` and `bikes_in_repair` |
| 10. Decisions | met | `main.py` doesn't change |
| 11. Test data | met | `make_loan(date(2099, 5, 7))` |
| 12. Tests | met | I ran them: 5 passed |

**The rule that I had to rewrite**

- Before: "Don't write loose numbers." Noa doubted about `days=3` in the test and about `25000`, which does have a name.
- Now: "An amount that has a meaning, such as the fee for each late day, is a constant in `prices.py`. It's written only once."

## 5. The agent with my rules

I asked it to count the bikes in repair and to show the number in `main.py`.

- **Met:** it used `load_bikes()` instead of opening the file, it compared with `BikeStatus.IN_REPAIR`, and it ran the tests.
- **Not met:** it calculated the number inside `main.py`. Rule 10 only talked about "the decisions about loans and reminders", so I added where the counts go and tried again. The second time, it created `bikes_in_repair` in `report.py`.

I undid the change with `git restore "*.py"`.
