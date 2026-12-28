# Testing a Parking Fee (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-incident-processor-tests`. It uses the same ideas in a different story: cases with `parametrize`, limits, an error, and a bug that the suite must catch. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A parking lot charges 2 euros per hour. The first 30 minutes are free, and a day never costs more than 15 euros. The function works, but nobody wants to touch it.

### Scope note

This is smaller than the student project, on purpose:

- One function instead of six modules.
- No files, network or async code.

---

## What to build

`parking.py`:

```python
def parking_fee(minutes):
    if minutes < 0:
        raise ValueError("The minutes cannot be negative")
    if minutes <= 30:
        return 0
    return min(minutes / 60 * 2, 15)
```

`test_parking.py`:

```python
import pytest

from parking import parking_fee


@pytest.mark.parametrize("minutes, fee", [(0, 0), (30, 0), (60, 2), (90, 3), (450, 15), (900, 15)])
def test_fee(minutes, fee):
    assert parking_fee(minutes) == fee


def test_negative_minutes_are_an_error():
    with pytest.raises(ValueError, match="negative"):
        parking_fee(-1)
```

- [ ] Start with one test for 60 minutes. Change `<=` to `<` in the function: the test doesn't notice it
- [ ] Ask the group for the cases that are missing, and add them with `parametrize`
- [ ] Repeat the change: now one case fails. Read together which one

Suggested pace: 8 minutes for the first test, 12 for the cases and the limits, 10 for the bugs and questions.

---

## Verify together

| Change in the function | Case that fails |
| ---------------------- | --------------- |
| `<= 30` becomes `< 30` | 30 minutes |
| `15` becomes `20` | 450 minutes doesn't notice it, 900 does |
| The first `if` is deleted | Negative minutes |

---

## Discussion questions

1. Why are 30 and 31 minutes more useful than 10 and 200?
2. Which case would you add for 31 minutes, and how would you calculate the expected value?
3. If all the tests pass, is the function correct?
