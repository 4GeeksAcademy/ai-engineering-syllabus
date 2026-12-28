# The Recipe Cards (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `support-ticket-triage-structured`. It uses the same ideas in a different story: a prompt in a file, a Pydantic model and a second attempt. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A cooking app turns the messages of its users into cards with a name, a time and a difficulty. The model sometimes answers with a word that the app doesn't know.

### Scope note

This is smaller than the student project, on purpose:

- The model is a function with two prepared answers, so everybody sees the same result without a key.
- One recipe and two attempts. There is no log and nothing is concurrent.

---

## What to build

Install it with `uv add pydantic`. No key is needed.

`prompts/recipe_v1.md`:

```markdown
You turn messages about cooking into cards.

Answer only with a JSON object: {"name": "...", "minutes": 0, "level": "EASY, MEDIUM or HARD"}
```

`main.py`:

```python
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Recipe(BaseModel):
    name: str
    minutes: int = Field(gt=0)
    level: Literal["EASY", "MEDIUM", "HARD"]


answers = [
    '{"name": "Potato omelette", "minutes": 40, "level": "Normal"}',
    '{"name": "Potato omelette", "minutes": 40, "level": "MEDIUM"}',
]


def fake_model(messages):
    return answers.pop(0)


prompt = Path("prompts/recipe_v1.md").read_text(encoding="utf-8")
messages = [
    {"role": "system", "content": prompt},
    {"role": "user", "content": "My potato omelette takes 40 minutes. It isn't hard, but turning it over is scary."},
]

for attempt in range(1, 3):
    answer = fake_model(messages)
    try:
        print(f"Attempt {attempt}: {Recipe.model_validate_json(answer)!r}")
        break
    except ValidationError as error:
        print(f"Attempt {attempt}: {error.errors()[0]['msg']}")
        messages.append({"role": "assistant", "content": answer})
        messages.append({"role": "user", "content": f"Correct your answer:\n{error}"})
```

- [ ] Before the second attempt, print `messages` and read the complete conversation
- [ ] Change the second answer so it's also wrong. What does the program show at the end?
- [ ] Edit the prompt without opening `main.py`

Suggested pace: 10 minutes for the model, 10 for the second attempt, 10 for the changes and questions.

---

## Verify together

```text
Attempt 1: Input should be 'EASY', 'MEDIUM' or 'HARD'
Attempt 2: Recipe(name='Potato omelette', minutes=40, level='MEDIUM')
```

- [ ] The error says which values are accepted, and that's exactly what the model needs
- [ ] The third attempt doesn't exist: the loop has a limit

---

## Discussion questions

1. What should the app do when the two attempts fail?
2. Is a valid card always a correct card?
3. What do we gain if the name of the file says its version?
