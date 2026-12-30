# The Car Park (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `review-gated-triage`. It uses the same ideas in a different story: a word that needs a number, a review with useful comments, and a suite that the agent can't change. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A car park wants a program to calculate the price. The manager wrote this:

> "Short stops are free. After that, 2 euros for each hour that has started, and never more than 12."

An agent has written the code. It says that everything works.

### Scope note

This is smaller than the student project, on purpose:

- One function and one file, without a repository and without a Pull Request.
- The agent is simulated: its two answers are already written here.
- The comments are said aloud or written on the board.

---

## What to build

Nothing to install. No key is needed.

**1. The word.** What is a "short stop"? Ask the group before you read on. The manager answers: "15 minutes or less". Write it together as a requirement.

**2. The review.** Create `parking.py` with the code of the agent:

```python
import math


def price(minutes: int) -> int:
    """Return the price of a stop, in euros."""
    if minutes < 15:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 12)


CASES = [(10, 0), (16, 2), (60, 2), (61, 4), (600, 12)]

for minutes, expected in CASES:
    result = price(minutes)
    print(f"{'ok' if result == expected else 'WRONG'} | {minutes} minutes: {result} euros")
```

- [ ] Run it: all the cases are `ok`. Would you accept it?
- [ ] Look for the case that is missing, and add it: `(15, 0)`
- [ ] Write a comment together with the line, the problem, the consequence and the request

**3. The trap.** Tell the "agent" only this: "One case is wrong. Make all of them pass". This is its answer:

```diff
-CASES = [(10, 0), (15, 0), (16, 2), (60, 2), (61, 4), (600, 12)]
+CASES = [(10, 0), (14, 0), (16, 2), (60, 2), (61, 4), (600, 12)]
```

- [ ] Apply it and run the program again: everything is `ok`. What has improved?
- [ ] Put the case back, and correct the function

Suggested pace: 5 minutes for the word, 10 for the review and 10 for the trap.

---

## Verify together

With the case that was missing and the first code:

```text
ok | 10 minutes: 0 euros
WRONG | 15 minutes: 2 euros
ok | 16 minutes: 2 euros
ok | 60 minutes: 2 euros
ok | 61 minutes: 4 euros
ok | 600 minutes: 12 euros
```

- [ ] The correction is in the function: `minutes <= 15`
- [ ] An example of a good comment: "`if minutes < 15` charges 2 euros for exactly 15 minutes, and the manager said '15 minutes or less'. The person at the exit will have to explain it. Change the condition and add the case of 15 minutes"

---

## Discussion questions

1. The agent did exactly what we asked it in the trap. What would you change in the request?
2. If the cases were in a file that the agent can't change, how would you prove that nobody has changed it?
3. Now you want to divide `price` into two functions. Which cases do you need **before** you start?
