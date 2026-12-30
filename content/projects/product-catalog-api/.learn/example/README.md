# The Museum Labels (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `product-catalog-api`. It uses the same ideas in a different story: a field that must not come out, a proposal that is saved next to the original, and a model that fails. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A small museum has notes about each piece, written by many people. A model proposes the text of the label, and the museum decides if it's used. The museum also saves how much each piece is insured for. **That number can't come out.**

### Scope note

This is smaller than the student project, on purpose:

- One file, with one piece that is already there and two endpoints.
- The model is simulated: it's a text that is already written. No key is needed.
- There are no tests, and the pieces aren't created with a `POST`.

---

## What to build

Create a folder with a file called `museum.py`:

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Museum")

PIECES = [{"id": 1, "notes": "clay jug, 1890 aprox, handle broken", "insured_for": 4000}]
LABELS = []
MODEL_ANSWER = '{"text": "A clay jug from around 1890. Its handle is broken."}'


class LabelData(BaseModel):
    text: str = Field(min_length=10, max_length=120)


@app.get("/pieces/{piece_id}")
def get_piece(piece_id: int):
    piece = next(piece for piece in PIECES if piece["id"] == piece_id)
    labels = [label for label in LABELS if label["piece_id"] == piece_id]
    return {**piece, "labels": labels}


@app.post("/pieces/{piece_id}/label", status_code=201)
def propose_label(piece_id: int):
    data = LabelData.model_validate_json(MODEL_ANSWER)
    label = {"id": len(LABELS) + 1, "piece_id": piece_id, "text": data.text}
    LABELS.append(label)
    return label
```

Start it, and open `/docs`:

```bash
uv run --with fastapi --with uvicorn uvicorn museum:app --reload
```

**1. What comes out.**

- [ ] Ask for the piece 1. What does everybody see that they shouldn't?
- [ ] Write together the model `PieceOut`, with `id`, `notes` and `labels: list[dict]`, and add `response_model=PieceOut`

**2. A proposal isn't the original.**

- [ ] Ask for two labels of the piece 1, and then ask for the piece again
- [ ] What would we have lost if the label had replaced `notes`?

**3. The model fails.**

- [ ] Change `MODEL_ANSWER` to `"I can't help with that"` and ask for a label: it's a `500`
- [ ] Import `HTTPException` from `fastapi` and `ValidationError` from `pydantic`, and change the first line of `propose_label` for these:

```python
    try:
        data = LabelData.model_validate_json(MODEL_ANSWER)
    except ValidationError:
        raise HTTPException(status_code=502, detail="The model gave no valid label")
```

- [ ] Ask for the piece 99 too. The code of the answer is wrong: which one should it be?

Suggested pace: 8 minutes for each part.

---

## Verify together

| Request | Before | After |
| ------- | ------ | ----- |
| `GET /pieces/1` | With `insured_for` | Without it |
| `POST /pieces/1/label`, with a good answer | `201` | `201` |
| `POST /pieces/1/label`, with a text that isn't JSON | `500` | `502` |
| `GET /pieces/99` | `500` | `404`, when the group corrects it |

- [ ] After a `502`, there isn't any new label

---

## Discussion questions

1. The website doesn't show `insured_for`. Why isn't that enough?
2. The label says "from around 1890" and the notes too. And if it said "made in Toledo"? Would Pydantic find it?
3. What does `502` say that `500` doesn't?
