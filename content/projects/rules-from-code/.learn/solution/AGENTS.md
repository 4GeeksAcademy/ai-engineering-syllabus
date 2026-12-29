# Ruta Norte

A library of bikes: its members take one for a week and bring it back. The program shows the bikes, the reminders of the late loans and the numbers of the month.

- Run it: `uv run main.py 2027-03-15`
- Test it: `uv run python -m pytest`

## Rules

1. Amounts of money are integers in cents, and their names end in `_cents`. Only `show_price` turns them into euros.
2. Only `storage.py` opens the files of `data/`. The other modules use its functions.
3. The functions that need the date receive it as `today`. Only `main.py` can call `date.today()`.
4. The status of a bike is a `BikeStatus`, never a text such as `"IN_REPAIR"`.
5. When a loan can't be done, raise `LoanError` with the bike and the reason.
6. Never use `except Exception`, and never hide an error by returning a value such as `0` or `None`.
7. Never show or save the phone of a member: not on the screen, not in a file, not in an error.
8. An amount that has a meaning, such as the fee for each late day, is a constant in `prices.py`. It's written only once.
9. A public function has a name that says what it calculates, and type hints in its parameters and its result.
10. The decisions about loans and reminders are in `loans.py`, and the counts in `report.py`. `main.py` only calls functions and shows results.
11. The tests create their own bikes and loans. They never read `data/`.
12. Before you finish, run `uv run python -m pytest`. All the tests must pass.
