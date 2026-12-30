# The Cinema Discount (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `support-ticket-replies`. It uses the same ideas in a different story: an ambiguous message, the questions, the checks that fail first and then the code. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

The manager of a cinema writes: "We want a discount for young people. Something nice, and small children don't pay, of course. For this weekend."

### Scope note

This is smaller than the student project, on purpose:

- One function and three requirements.
- There is no model, no cost and no real tests with pytest.
- The note is only spoken, not written.

---

## What to build

Nothing to install. No key is needed.

First, the group asks questions, and you answer as the manager: young is **under 26**, the ticket costs **6 euros instead of 9**, and a small child is **under 3**. Then write the checks, before the code:

```python
def price(age):
    raise NotImplementedError


CHECKS = [
    ("R1: under 26, 6 euros", 25, 6),
    ("R2: 26 or more, 9 euros", 26, 9),
    ("R3: under 3, free", 2, 0),
]

for name, age, expected in CHECKS:
    try:
        result = "ok" if price(age) == expected else f"wrong: {price(age)}"
    except NotImplementedError:
        result = "not done yet"
    print(f"{name} | {result}")
```

And now, the code that an agent could write if it read the message too quickly. Change only the function:

```python
def price(age):
    if age < 26:
        return 6
    return 9
```

- [ ] Write the questions of the group before you give any number
- [ ] Run the first version: everything is `not done yet`
- [ ] Change the function, run it again and ask what is missing in the code
- [ ] Fix the code. Nobody touches the checks

Suggested pace: 8 minutes for the questions, 5 for the checks and 12 for the code and the discussion.

---

## Verify together

Before the code:

```text
R1: under 26, 6 euros | not done yet
R2: 26 or more, 9 euros | not done yet
R3: under 3, free | not done yet
```

After the code:

```text
R1: under 26, 6 euros | ok
R2: 26 or more, 9 euros | ok
R3: under 3, free | wrong: 6
```

- [ ] The third check found something that the message did say, and the code forgot
- [ ] To fix it, the function changes, not the list of checks

---

## Discussion questions

1. The agent proposes to change R3 to 6 euros, "so everything is ok". What do you answer?
2. Which question did nobody ask? For example, how does the cinema know the age?
3. If the discount costs the cinema 200 euros a week, which number would tell you that it's worth it?
