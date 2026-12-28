# Guest List at the Door: Search and Measure (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `sorted-id-lookup-tool`. It uses the same ideas in a different story: two ways to search, a fair measurement and a conclusion supported by numbers. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A festival checks at the door if each code is on the guest list. With 2,000 guests nobody notices the wait. This year there will be 200,000.

### Scope note

This is smaller than the student project, on purpose:

- Two strategies, linear and binary, instead of three. Leave the dictionary for the discussion.
- Codes that are whole numbers, without files.
- No program for looking up guests: only the measurement.

---

## What to build

- [ ] Before coding, search for 23 in `[4, 8, 15, 16, 23, 42]` on the board with both strategies
- [ ] `linear_search` and `binary_search`, which return the position or `-1`
- [ ] A list with `list(range(0, 400_000, 2))`. All the odd numbers are missing, so it is easy to search for guests who aren't on the list
- [ ] Measure 50 missing codes with 2,000 and 200,000 guests

Suggested pace: 5 minutes on the board, 12 for the code, 8 for reading the results.

---

## Verify together

- [ ] On the board: the linear search compares 5 numbers, and the binary one examines 2 (15 and then 23), with the middle at `(low + high) // 2`
- [ ] The first code, the last one and a missing one work with both
- [ ] With 100 times more guests, the linear time grows about 100 times, and the binary time barely changes

---

## Discussion questions

1. Why do we search for the same codes with both strategies?
2. This list was created in order. What cost are we not seeing?
3. What would you gain and lose with a dictionary?
