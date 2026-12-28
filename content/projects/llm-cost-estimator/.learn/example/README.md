# Moving Quote: Functions in Modules (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `llm-cost-estimator`. It uses the same ideas in a different story: one function per calculation, three modules, a default value and a library installed with `uv`. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A moving company charges by distance and by hour of work. A customer wants to know the price of a move before booking it.

### Scope note

This is smaller than the student project, on purpose:

- One company instead of two models, so there is no difference to calculate.
- Two calculations instead of five.
- No rejection of negative numbers. Leave it for the discussion.

---

## What to build

- [ ] `quote.py`: `distance_cost(km, price_per_km)` and `move_cost(km, hours, price_per_km, price_per_hour)`, which reuses the first one
- [ ] `display.py`: `format_money(amount, decimals=2)` and a `rich` table with the three amounts
- [ ] `main.py`: ask for the data and call the other modules, without calculations
- [ ] Install the library with `uv add rich`

Suggested pace: 8 minutes for `quote.py`, 10 for the table, 7 for running it from a fresh clone and questions.

---

## Verify together

With 40 km, 3 hours, $0.75 per km and $45.50 per hour, calculate the result by hand first:

- [ ] Distance: 40 × 0.75 = $30.00
- [ ] Work: 3 × 45.50 = $136.50
- [ ] Total: $166.50
- [ ] After deleting the `.venv` folder, `uv run main.py` still works

---

## Discussion questions

1. Which file would you open if the company changed the way it calculates the price? And if it wanted another currency symbol?
2. Why does `move_cost` call `distance_cost` instead of repeating the multiplication?
3. What should happen if the customer types -40 km, and in which file would you write it?
