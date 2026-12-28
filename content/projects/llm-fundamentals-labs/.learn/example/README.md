# The Menu That Costs Money (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `llm-fundamentals-labs`. It uses the same habit in a different story: predict, measure and compare. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A restaurant sends its menu to a language model in each question that a customer asks. The same data can be written in several ways. Which one is the cheapest?

### Scope note

This is smaller than the student project, on purpose:

- Only tokens and cost. There is no temperature, context or labels.
- No calls to a model, so you don't need a key.

---

## What to build

Install it with `uv add tiktoken`. Run it once before the class: the first time, it downloads its vocabulary.

```python
import json

import tiktoken

PRICE = 0.50  # Dollars per million tokens. This price is invented
CALLS = 100_000
menu = [{"dish": "Tomato soup", "price": 6}, {"dish": "Mushroom rice", "price": 12}, {"dish": "Lemon cake", "price": 5}]

versions = {
    "Indented JSON": json.dumps(menu, indent=4),
    "Compact JSON": json.dumps(menu, separators=(",", ":")),
    "Plain lines": "\n".join(f"{item['dish']}: {item['price']}" for item in menu),
}

encoding = tiktoken.get_encoding("o200k_base")
for name, text in versions.items():
    tokens = len(encoding.encode(text))
    print(f"{name}: {len(text)} characters, {tokens} tokens, ${tokens * CALLS * PRICE / 1_000_000:.2f}")
```

- [ ] Ask the group to order the three versions from cheapest to most expensive before you run it
- [ ] Print the three texts, and look for what is repeated in each line
- [ ] Add ten dishes and predict which version grows the most

Suggested pace: 8 minutes for the predictions, 12 for the code, 10 for the changes and questions.

---

## Verify together

```text
Indented JSON: 193 characters, 63 tokens, $3.15
Compact JSON: 102 characters, 33 tokens, $1.65
Plain lines: 46 characters, 21 tokens, $1.05
```

- [ ] The three versions have the same information, and they don't cost the same
- [ ] The names of the keys are paid in each dish

---

## Discussion questions

1. When would you choose a version that isn't the cheapest?
2. What happens with the cost if the menu is sent again in each message of a conversation?
3. Why is this count only an estimate for other models?
