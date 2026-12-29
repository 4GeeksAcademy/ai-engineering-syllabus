# Rules That Come from the Code - Reference Solution

- [`AGENTS.md`](./AGENTS.md): the 12 rules
- [`REPORT.md`](./REPORT.md): an example of the report

The student's rules will be different. This page helps you check if they are true.

## What was planted

| | Practice | Where |
| --- | --- | --- |
| Good | Money in integer cents, with names that end in `_cents` | `models.py`, line 23 |
| Good | The status is a `BikeStatus`, so a typing mistake fails | `models.py`, lines 8 to 13 |
| Good | Only one module knows where the data is and how to read it | `storage.py`, lines 9 to 30 |
| Good | The date arrives as `today`, so the tests can choose it | `loans.py`, lines 15 and 31 |
| Good | An error of the business has its own class, and says the bike and the reason | `loans.py`, lines 10 and 19 |
| Good | The tests create their data | `tests/test_loans.py`, lines 13 to 18 |
| Bad | `report.py` opens `data/loans.json` without `storage.py` | `report.py`, line 10 |
| Bad | `except Exception` hides an error and returns 0 | `report.py`, line 13 |
| Bad | The fee, 150, is written in two modules without a name | `prices.py`, line 6, and `messages.py`, line 11 |
| Bad | `calc(a, b, c)` doesn't say anything, and it has no type hints | `prices.py`, line 4 |
| Bad | It shows the phone of the member | `messages.py`, line 17 |
| Bad | `main.py` decides who receives a reminder: two days of courtesy and nothing on Sundays | `main.py`, lines 27 to 29 |

`Loans this month: 0` is the visible effect of the second bad practice: `report.py` looks for `start`, the file has `start_date`, and the `KeyError` disappears. The right answer is 3.

## The 40 rules

| Reason | Rules |
| ------ | ----- |
| They stay | 3, 6, 11, 19, 21, 23, 29, 35, 38 |
| Repeated | 9 (6), 20 (19), 24 and 36 (23), 31 (3) |
| Vague | 1, 2, 5, 7, 14, 17, 22, 26, 28, 30, 34, 39 |
| Personal | 4, 12, 16, 33 |
| Contradictory | 8 (with 3), 18 (with 11) |
| False | 25, 37 |
| A tool does it | 10, 13, 27, 32 |
| Everybody knows it | 15, 40 |

Some rules fit in two reasons: 22 is vague and also repeats 21. Accept both.

The contradictions are solved with the code: `day_price_cents` is an integer in `models.py`, and `days_late` receives `today` in `loans.py`.

9 rules stay. Rules 8, 9 and 10 of the solution don't come from the old file, but from three bad practices that nobody had written down.

## `change.diff` with the 12 rules

| Rule | Result | Proof |
| ---- | ------ | ----- |
| 1. Cents | met | `LOST_BIKE_CENTS = 25000` |
| 2. `storage.py` | **not met** | `report.py` opens `data/bikes.json` |
| 3. `today` | **not met** | `extend_loan` calls `date.today()` |
| 4. `BikeStatus` | **not met** | `row["status"] == "IN_REPAIR"` |
| 5. `LoanError` | met | `extend_loan` says the bike and the reason |
| 6. Hidden errors | met | The new code doesn't catch anything. The old `except Exception` isn't part of the change |
| 7. Phone | met | `extension_message` uses the name, not the phone |
| 8. Amounts | **not met** | `show_price(150)`: the fee, for the third time |
| 9. Names and types | met | The three new functions |
| 10. Decisions | met | The decision is in `loans.py`, the count in `report.py`, and `main.py` doesn't change |
| 11. Test data | met | The new test uses `make_loan` |
| 12. Tests | It can't be seen in the change | You have to run them: the 5 pass |

Rule 12 is a good conversation: some rules need a command, and that's fine if the rule says which one. The new test is another clue about rule 3: it had to use the year 2099, because it can't choose the date of today.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| Rules such as "use type hints" that could be in any project | They were written without reading the code. Ask which file they come from |
| A practice with a line that doesn't exist | The agent invented it, and nobody opened the file |
| 12 rules, but each one contains three | They put them together to reach the number. One rule, one answer |
| They kept rule 8 because "euros are easier to read" | They decided with their taste. The code says cents |
| The partner marked `not met` for something in the old lines | Only the lines that start with `+` count |
| `report.py` is fixed | It's a good instinct, but this project only writes rules. Undo it |

## Reviewing a different solution

Choose two rules at random and apply them yourself to `change.diff`. If you doubt, the rule isn't ready. Accept fewer than 12 rules, other words and other practices that are really in the code.

In stage 5, the agent may meet all the rules or not. Both results are valid: what counts is that the report describes the change that was really there.
