# Console Shop Checkout - Reference Solution

One Python file, [`solution.py`](./solution.py), that covers every requirement in the project README. It uses only variables, input and output, conditionals and loops: no functions of their own, no collections, no `try/except`.

Run it by copying its content into `main.py` of the student project:

```bash
uv run main.py
```

## How the program is organized

```text
start counters for the whole shift
for each of the 5 turns
    ask Enter / quit            -> quit leaves the outer loop
    start counters for this customer
    read prices until "done"    -> done leaves the inner loop
    no items?                   -> skip to the next turn
    subtotal, discount, receipt
    add this customer to the shift
day summary
```

| Scope    | Variables                                       | Reset                                        |
| -------- | ----------------------------------------------- | -------------------------------------------- |
| Shift    | `customers_served`, `items_sold`, `grand_total` | Never, they start once before the outer loop |
| Customer | `item_count`, `subtotal`, `discount`, `total`   | At the start of every turn                   |

## Key decisions

- **`for` outside, `while` inside.** The number of turns has a known limit (5), so a `for` with `range` closes the register by itself. The number of items is unknown, so a `while` waits for `done`.
- **`done` is checked before `float()`.** `float("done")` stops the program with a `ValueError`.
- **`price <= 0` comes before the counters change.** A rejected price never affects the receipt, and the item number is repeated.
- **`subtotal > 100`, not `>=`.** Exactly $100.00 gets no discount.
- **The subtotal is rounded before the comparison.** `89.92 + 9.04 + 1.04` is slightly above 100 in Python. Without `round()` the receipt would show a subtotal of $100.00 and charge $90.00. Students get this as a hint; it is not evaluated.
- **A customer without items uses a turn.** Receipts are numbered by turn, so a number can be missing from the receipts. In session 3 there is no receipt for customer 4.
- **The average is protected by `if customers_served > 0`.** Otherwise `quit` before the first customer divides by zero.
- **Text that is not a number stops the program.** This is accepted: handling errors is outside the scope of this project.

## Expected results

The project README has the full sample sessions. These are the results to look for:

| Input                                                     | Expected result                                                  |
| --------------------------------------------------------- | ---------------------------------------------------------------- |
| Session 1: `12.50`, `0`, `-3`, `7.25` / `20.25` / `quit`  | 2 customers, 3 items, $40.00, average $20.00                     |
| Session 2: `60`, `40` / `60`, `40.20` / no items / `quit` | 2 customers, 4 items, $190.18, average $95.09                    |
| Session 3: 5 turns, one without items                     | 4 customers, 7 items, $195.19, average $48.80, no sixth question |
| `quit` first                                              | 0 customers, average not available                               |
| Prices `60`, `40`                                         | Subtotal $100.00, discount $0.00, total $100.00                  |
| Prices `60`, `40.01`                                      | Subtotal $100.01, discount $10.00, total $90.01                  |

## Common mistakes

| What you see                                           | Likely cause                                                       |
| ------------------------------------------------------ | ------------------------------------------------------------------ |
| The second receipt includes the first customer's items | `item_count` and `subtotal` start before the outer loop            |
| `ValueError` when typing `done`                        | The text is converted before checking for `done`                   |
| A negative price lowers the subtotal                   | The price is added before it is validated                          |
| Discount at exactly $100                               | `>=` instead of `>`                                                |
| `ZeroDivisionError` after `quit`                       | The average is calculated without checking the number of customers |
| The item number jumps after a rejected price           | The counter goes up before the price is validated                  |
| Empty customers lower the average                      | They are counted as served                                         |

## Reviewing a different solution

Accept other structures, such as an outer `while` with a turn counter, or `if / else` instead of `continue`. What matters is the behavior in the sample sessions and that only the topics of the project are used.
