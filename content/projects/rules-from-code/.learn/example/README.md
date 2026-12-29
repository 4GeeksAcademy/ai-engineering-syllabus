# The Bakery Orders (Class Example)

> **For instructors:** Short live demo (about 20 minutes) for `rules-from-code`. It uses the same ideas in a different story: read the code, write a rule that can be checked and apply it to a change. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A bakery has a small program for its orders. An agent helps to write it, and its `AGENTS.md` has five rules. The baker says that the agent doesn't follow them, but nobody can say which one.

### Scope note

This is smaller than the student project, on purpose:

- One file and five rules, instead of seven modules and forty rules.
- The group does the review together, so nobody has to look for a partner.
- The agent doesn't write anything here.

---

## What to build

Nothing to install. No key is needed.

```python
PRICES_CENTS = {"bread": 180, "cake": 1450}


def total_cents(order):
    return sum(PRICES_CENTS[name] * units for name, units in order.items())


def ticket(customer, order):
    try:
        return f"{customer}: {total_cents(order)} cents"
    except KeyError:
        return f"{customer}: 0 cents"


print(ticket("Ada", {"bread": 2, "cake": 1}))
print(ticket("Leo", {"pizza": 3}))
```

The rules of the bakery:

1. Write good code.
2. The names of the amounts end in `_cents`.
3. Show the prices in a nice way.
4. Be careful with errors.
5. The agent must say good morning.

And a change that the agent proposes:

```diff
+DELIVERY = 3.5
+
+def delivery_ticket(customer, order):
+    return f"{customer}: {total_cents(order) + DELIVERY} cents"
```

- [ ] Run the program and ask what is wrong with Leo's ticket
- [ ] Ask the group to apply the five rules to the change, each person alone. Then compare the answers
- [ ] Rewrite rule 4 together, with the ticket of Leo as proof

Suggested pace: 5 minutes for the code, 8 for the review and 7 for the new rule.

---

## Verify together

```text
Ada: 1810 cents
Leo: 0 cents
```

- [ ] Leo's order has a product that doesn't exist, and the program hides it
- [ ] With rule 2, everybody gives the same answer: `DELIVERY` doesn't meet it
- [ ] With rules 1, 3 and 4, there are different answers. Nobody is wrong: the rules are

A possible rule 4: "If a product isn't in `PRICES_CENTS`, the program stops with the name of the product. It never shows 0."

---

## Discussion questions

1. Rule 5 can be checked. Is that enough to keep it?
2. Rule 2 found a problem with the name. Which other problem does `3.5` have?
3. If the agent doesn't meet a good rule, what would you do next?
