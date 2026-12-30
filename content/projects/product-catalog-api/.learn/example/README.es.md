# Las cartelas del museo (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `product-catalog-api`. Usa las mismas ideas en otra historia: un campo que no debe salir, una propuesta que se guarda junto al original y un modelo que falla. Los estudiantes siguen el enunciado completo en el `README.es.md` de la raíz del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un museo pequeño tiene notas sobre cada pieza, escritas por muchas personas. Un modelo propone el texto de la cartela, y el museo decide si se usa. El museo también guarda por cuánto está asegurada cada pieza. **Ese número no puede salir.**

### Nota de alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Un archivo, con una pieza que ya está ahí y dos endpoints.
- El modelo es simulado: es un texto que ya está escrito. No hace falta clave.
- No hay tests, y las piezas no se crean con un `POST`.

---

## Qué construir

Cread una carpeta con un archivo llamado `museum.py`:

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

Arrancadlo y abrid `/docs`:

```bash
uv run --with fastapi --with uvicorn uvicorn museum:app --reload
```

**1. Lo que sale.**

- [ ] Pedid la pieza 1. ¿Qué ve todo el mundo que no debería ver?
- [ ] Escribid entre todos el modelo `PieceOut`, con `id`, `notes` y `labels: list[dict]`, y añadid `response_model=PieceOut`

**2. Una propuesta no es el original.**

- [ ] Pedid dos cartelas de la pieza 1 y después pedid otra vez la pieza
- [ ] ¿Qué habríamos perdido si la cartela hubiera sustituido a `notes`?

**3. El modelo falla.**

- [ ] Cambiad `MODEL_ANSWER` por `"I can't help with that"` y pedid una cartela: es un `500`
- [ ] Importad `HTTPException` de `fastapi` y `ValidationError` de `pydantic`, y cambiad la primera línea de `propose_label` por estas:

```python
    try:
        data = LabelData.model_validate_json(MODEL_ANSWER)
    except ValidationError:
        raise HTTPException(status_code=502, detail="The model gave no valid label")
```

- [ ] Pedid también la pieza 99. El código de la respuesta está mal: ¿cuál debería ser?

Ritmo sugerido: 8 minutos para cada parte.

---

## Verificar juntos

| Petición | Antes | Después |
| -------- | ----- | ------- |
| `GET /pieces/1` | Con `insured_for` | Sin él |
| `POST /pieces/1/label`, con una respuesta buena | `201` | `201` |
| `POST /pieces/1/label`, con un texto que no es JSON | `500` | `502` |
| `GET /pieces/99` | `500` | `404`, cuando el grupo lo corrija |

- [ ] Después de un `502`, no hay ninguna cartela nueva

---

## Preguntas para el debate

1. La web no muestra `insured_for`. ¿Por qué no es suficiente?
2. La cartela dice "de alrededor de 1890", y las notas también. ¿Y si dijera "hecha en Toledo"? ¿Lo encontraría Pydantic?
3. ¿Qué dice `502` que no diga `500`?
