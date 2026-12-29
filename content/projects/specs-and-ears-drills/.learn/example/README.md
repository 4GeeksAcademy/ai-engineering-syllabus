# The Coffee Machine (Class Example)

> **For instructors:** Short live demo (about 20 minutes) for `specs-and-ears-drills`. It uses the same ideas in a different story: from a vague sentence to a requirement, what a program can check and what only a person can. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

An office is going to order a coffee machine. The person who asks for it only wrote one sentence: "The coffee should be good." The factory will build exactly what is written.

### Scope note

This is smaller than the student project, on purpose:

- Three patterns instead of five, and no tasks.
- The checker has 5 vague words.
- There is no scope, no change and no review in a file.

---

## What to build

Nothing to install. No key is needed.

```python
import re

VAGUE = ["fast", "nice", "easy", "should", "good"]
REQUIREMENTS = [
    "The coffee should be good.",
    "When a person pays, the machine shall serve the coffee in 40 seconds or less.",
    "If there is no milk, then the machine shall turn off the buttons that need it.",
    "When a person pays, the machine shall explode.",
]


def problems(text):
    found = [word for word in VAGUE if re.search(rf"\b{word}\b", text)]
    if text.count("shall") != 1:
        found.append("it needs one shall")
    return found


for text in REQUIREMENTS:
    print(f"{problems(text) or 'ok'} | {text}")
```

- [ ] Before you run it, ask the group what the factory could build with "The coffee should be good"
- [ ] Write together two requirements, one with `When` and one with `If`. Then compare them with the ones of the program
- [ ] Run the program and ask which of the four lines worries them

Suggested pace: 5 minutes for the first sentence, 8 to write and 7 for the result.

---

## Verify together

```text
['should', 'good', 'it needs one shall'] | The coffee should be good.
ok | When a person pays, the machine shall serve the coffee in 40 seconds or less.
ok | If there is no milk, then the machine shall turn off the buttons that need it.
ok | When a person pays, the machine shall explode.
```

- [ ] The first one has three problems of form
- [ ] The last one has a perfect form, and nobody would want that machine
- [ ] So the program checks the form, and a person checks the idea

---

## Discussion questions

1. Who decides that 40 seconds is right: the factory or the office?
2. What is missing in the requirement of the milk? What does a person see on the machine?
3. Tomorrow they ask for tea too. Do you change the machine first, or the requirements?
