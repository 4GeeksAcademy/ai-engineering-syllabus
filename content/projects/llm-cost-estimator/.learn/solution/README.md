# LLM Cost Estimator - Reference Solution

Three modules that cover every requirement in the project README, using only variables, conditionals, loops, functions, modules and `uv`:

- [`pricing.py`](./pricing.py): one function per calculation
- [`display.py`](./display.py): money format and `rich` table
- [`main.py`](./main.py): questions and calls, without calculations

Copy the three files to a project created from `python-hello` and run:

```bash
uv add rich
uv run main.py
```

## Key decisions

- **`cost_of_tokens` is the only place that divides by 1 million.** `cost_per_call` calls it twice.
- **`monthly_cost` calls `daily_cost`.** The 30 days live in `DAYS_PER_MONTH`.
- **`decimals=2` is a default value.** Only the row for one call passes `decimals=6`.
- **Nothing is rounded until it is shown.** Rounding the cost per call first would change the monthly cost.
- **`cost_difference` uses an `if`**, so the difference is never negative.
- **Two input functions**, one for whole numbers and one for prices. A single function with a parameter is also valid.
- **Money uses `float`**, which can round a half cent down: $4.815 is shown as $4.81. The five examples avoid those amounts.

## Expected results

| # | Uses | Per call A | Per call B | Month A | Month B | What it checks |
| - | ---- | ---------: | ---------: | ------: | ------: | -------------- |
| 1 | 1200, 300, 1000 | $0.001050 | $0.008100 | $31.50 | $243.00 | normal case |
| 2 | 200, 50, 1000 | $0.000040 | $0.000110 | $1.20 | $3.30 | less than a cent per call |
| 3 | 8000, 0, 2000 | $0.000160 | $0.001040 | $9.60 | $62.40 | zero output tokens |
| 4 | 500, 4000, 200 | $0.048150 | $0.016500 | $288.90 | $99.00 | cheaper input, higher total |
| 5 | 100000, 2000, 50 | $0.270000 | $0.135000 | $405.00 | $202.50 | long documents |

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The cost per call is $0.00 | `format_money` is called without `decimals=6` |
| Costs a million times too high | Missing division by 1,000,000 |
| A second negative number is accepted | `if` instead of `while` |
| `ModuleNotFoundError: rich` in a fresh clone | `rich` was installed with `pip`, or `pyproject.toml` was not pushed |
| `rich` raises an error in `add_row` | A number was passed instead of text |

## Reviewing a different solution

Accept other function names in `display.py` and other ways to organize the questions. Calculations inside `display.py` that call functions from `pricing.py` are fine; an operator such as `*` in `main.py` is not.
