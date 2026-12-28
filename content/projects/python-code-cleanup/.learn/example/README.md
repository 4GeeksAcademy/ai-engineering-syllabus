# Cleaning a Program Together (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-code-cleanup`. The group reads the warnings of a small program, fixes them one by one, and makes a commit for each type of change. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A theater calculates the price of a group of tickets. The program works, but nobody wants to read it.

### Scope note

This is smaller than the student project, on purpose:

- One file instead of two projects.
- Few warnings of each type.

---

## What to build

`main.py`, before:

```python
import os
from datetime import date
import json

def GroupPrice(people, price):
    discount = 0.8 if people >= 10 else 1  # groups of ten people or more pay only eighty percent
    return people * price * discount

print(GroupPrice(12, 20))
```

`main.py`, after:

```python
GROUP_SIZE = 10
GROUP_DISCOUNT = 0.8


def group_price(people: int, price: float) -> float:
    """Return the total price. From 10 people, the group pays 80%."""
    discount = GROUP_DISCOUNT if people >= GROUP_SIZE else 1
    return people * price * discount


print(group_price(12, 20))
```

- [ ] Run `ruff check --statistics` with the rules of the project, and classify the warnings: which ones could be a real error?
- [ ] Fix the safe ones with `--fix` and read the `git diff`
- [ ] Write two docstrings: one that repeats the name, and one that answers a question
- [ ] Add the type hints, call `group_price("12", 20)` and run pyright

Suggested pace: 8 minutes for the warnings, 12 for the changes, 10 for the types and questions.

---

## Verify together

```text
192.0
```

- [ ] Both versions show the same result
- [ ] With `group_price("12", 20)`, pyright finds the mistake without running the program

---

## Discussion questions

1. Which warnings would you accept in a program that you will use only once?
2. Why is it better to make a commit before running `--fix`?
3. What does the constant `GROUP_SIZE` explain that the comment didn't?
