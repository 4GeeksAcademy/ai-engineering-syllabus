# The Museum Guide (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `support-ticket-triage-evals`. It uses the same ideas in a different story: a small golden set, two versions and a decision. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A museum has a guide that tells each visitor which room to go to. Somebody rewrote its prompt and says that it's better now. The museum has 5 questions with their correct room.

### Scope note

This is smaller than the student project, on purpose:

- 5 cases instead of 10, and only one thing to check.
- The answers are saved, so there are no calls and everybody sees the same numbers.
- There is no cost, latency or streaming.

---

## What to build

Nothing to install. No key is needed.

```python
golden = {
    "Where are the mummies?": "EGYPT",
    "I want to see dinosaurs": "FOSSILS",
    "Is there anything about pharaohs?": "EGYPT",
    "My daughter loves volcanoes": "EARTH",
    "Where can I see stones that shine?": "EARTH",
}
answers = {
    "v1": ["EGYPT", "FOSSILS", "EGYPT", "FOSSILS", "FOSSILS"],
    "v2": ["EGYPT", "FOSSILS", "FOSSILS", "EARTH", "EARTH"],
}


def right(version):
    return [answer == room for answer, room in zip(answers[version], golden.values())]


for version in answers:
    print(f"{version}: {sum(right(version))} of {len(golden)}")

for question, before, after in zip(golden, right("v1"), right("v2")):
    if before != after:
        print(f"{'Fixed' if after else 'Broken'}: {question}")
```

- [ ] Show only the two scores, and ask which version the group would publish
- [ ] Then show the cases that changed, and ask again
- [ ] Write one more question for the golden set, one that is difficult on purpose

Suggested pace: 8 minutes for the scores, 12 for the cases that changed, 10 for the new question and the discussion.

---

## Verify together

```text
v1: 3 of 5
v2: 4 of 5
Broken: Is there anything about pharaohs?
Fixed: My daughter loves volcanoes
Fixed: Where can I see stones that shine?
```

- [ ] The new version gets one more right, and it broke a question that worked
- [ ] With 5 cases, one more is a very small difference

---

## Discussion questions

1. If the mummies are the most visited room, does your decision change?
2. What would happen if one of the 5 questions were inside the prompt?
3. How many cases would you need to be more sure?
