# Gym Membership: From a Description to Dataclasses (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-digital-wallet-domain-model`. It uses the same ideas in a different story: a class diagram, dataclasses with types, one object that contains others, and an operation that can fail. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A gym sells passes with a number of visits. Each time a member comes in, one visit is used. If there are none left, the door doesn't open, but the attempt is recorded.

### Scope note

This is smaller than the student project, on purpose:

- Two classes instead of four.
- One operation instead of three.
- No JSON file: create the objects in the code.
- No operation between two objects. Leave it for the discussion.

---

## What to build

```mermaid
classDiagram
    class Member {
      +str name
      +int visits_left
      +list~Entry~ entries
      +check_in() Entry
    }
    class Entry {
      +str date
      +str status
    }
    Member "1" --> "0..*" Entry : entries
```

- [ ] Draw the diagram on the board from the description, before writing code
- [ ] `Entry` with `date` and `status`, and `Member` with its three fields
- [ ] Try `entries: list[Entry] = []` first, read the error together, and fix it with `field(default_factory=list)`
- [ ] `check_in(date)` uses one visit, or records the entry as `denied`, and always returns the entry

Suggested pace: 8 minutes for the diagram, 15 for the classes, 7 for questions.

---

## Verify together

With a member who has 1 visit left and checks in twice:

- [ ] The first entry is `allowed` and there are 0 visits left
- [ ] The second one is `denied` and there are still 0 visits left, not -1
- [ ] Both entries are in the history
- [ ] A second member has an empty history

---

## Discussion questions

1. Why does the denied entry have to be recorded?
2. If a member could give visits to another member, which class would have that method?
3. Which line of the diagram would change if an entry could belong to two members?
