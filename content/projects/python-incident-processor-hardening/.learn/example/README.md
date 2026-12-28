# The Recipe With a Wrong Price (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-incident-processor-hardening`. It uses the same ideas in a different story: a bad line that is skipped, a problem that stops the program, and a log. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A bakery calculates the cost of a cake from a list of ingredients. One price is written wrong, and today the program shows a traceback instead of a cost.

### Scope note

This is smaller than the student project, on purpose:

- The data is in the code, not in a file.
- One reason to skip a line instead of three.
- The log goes to the screen, as text.

---

## What to build

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)

LINES = ["flour,1.20", "butter,2.50", "sugar,one euro", "eggs,1.80"]


def read_prices(lines):
    if not lines:
        raise ValueError("The recipe has no ingredients")
    prices = {}
    for number, line in enumerate(lines, start=1):
        name, price = line.split(",")
        try:
            prices[name] = float(price)
        except ValueError:
            logging.warning("line %s skipped: the price is not a number", number)
    return prices


for recipe in (LINES, []):
    try:
        prices = read_prices(recipe)
        print(f"Cost: {sum(prices.values()):.2f} with {len(prices)} ingredients")
    except ValueError as error:
        logging.error("stopped: %s", error)
```

- [ ] Start without any `try`, and read the traceback together: which line, which value, which error
- [ ] Add the inner `try/except`. Ask why it is inside the loop
- [ ] Add the `raise`, and the `except` that shows it
- [ ] Change `except ValueError` to `except Exception`, write `pricess[name]` by mistake, and look at what happens

Suggested pace: 8 minutes for the traceback, 12 for the two ways to react, 10 for `except Exception` and questions.

---

## Verify together

```text
WARNING line 3 skipped: the price is not a number
Cost: 5.50 with 3 ingredients
ERROR stopped: The recipe has no ingredients
```

- [ ] One bad line doesn't lose the others
- [ ] An empty recipe is not a cost of 0: it is an error

---

## Discussion questions

1. The cost is now lower than the real one. Who should know it, and how?
2. Why does the log say the number of the line and not its content?
3. Which errors would you prefer not to catch?
