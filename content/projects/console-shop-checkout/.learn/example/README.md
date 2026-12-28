# Van Loading Station: Nested Loops in the Console (Class Example)

> **For instructors:** Short live demo (about 20 minutes) for `console-shop-checkout`. It uses the same ideas in a different story: a loop inside a loop, a word that ends the input, validation, and totals. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A delivery company loads up to 3 vans each morning. For each van, a worker types the weight of every package and then `full`. A van that carries **more than 50 kg** pays a fixed extra fee of $15. At the end, the manager wants the totals for the morning.

### Scope note

This is smaller than the student project, on purpose:

- 3 vans instead of 5 customers.
- A fixed fee instead of a percentage discount.
- One line per van instead of a full receipt.
- No average, and no special case for an empty van. Leave both for the discussion, because students must solve them in the project.

---

## What to build

### One van first (inner loop)

- [ ] Read weights until the worker types `full`
- [ ] Check for `full` before converting the text to a number
- [ ] Reject weights of zero or less and ask again
- [ ] Count the packages and add up the weight
- [ ] Add the $15 fee only above 50 kg

### Then several vans (outer loop)

- [ ] Repeat for up to 3 vans, or until the worker types `close`
- [ ] Restart the package count and the weight for each van
- [ ] Keep separate totals for the whole morning

Suggested pace: 8 minutes for one van, 7 minutes for the outer loop, 5 minutes for tracing and questions.

---

## Verify together

Trace this session by hand on the board before running it:

```text
Van 1 of 3 (Enter to load, close to finish):
Package 1 weight (or full): 30
Package 2 weight (or full): 20
Package 3 weight (or full): full
Van 1: 2 packages, 50.0 kg, fee $0.00
Van 2 of 3 (Enter to load, close to finish):
Package 1 weight (or full): 25.5
Package 2 weight (or full): -4
Weight must be greater than zero.
Package 2 weight (or full): 26
Package 3 weight (or full): full
Van 2: 2 packages, 51.5 kg, fee $15.00
Van 3 of 3 (Enter to load, close to finish): close
Vans: 2, packages: 4, fees: $15.00
```

- [ ] The rejected weight does not change the package number
- [ ] Exactly 50 kg pays no fee
- [ ] The second van starts from zero
- [ ] With 3 vans, the program ends without asking for a fourth

---

## Discussion questions

1. What happens if `packages` and `weight` start before the outer loop instead of inside it?
2. Why is the outer loop a `for` and the inner loop a `while`?
3. If the manager also wanted the average weight per van, what could go wrong when no van was loaded?
