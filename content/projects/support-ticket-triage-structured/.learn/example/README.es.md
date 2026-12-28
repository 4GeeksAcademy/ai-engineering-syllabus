# Las fichas de recetas (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `support-ticket-triage-structured`. Usa las mismas ideas en otra historia: un prompt en un archivo, un modelo de Pydantic y un segundo intento. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una app de cocina convierte los mensajes de sus usuarios en fichas con un nombre, un tiempo y una dificultad. A veces el modelo responde con una palabra que la app no conoce.

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- El modelo es una función con dos respuestas preparadas, así que todo el mundo ve el mismo resultado sin clave.
- Una receta y dos intentos. No hay log ni concurrencia.

---

## Qué construir

Instálalo con `uv add pydantic`. No hace falta clave.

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

- [ ] Antes del segundo intento, imprime `messages` y leed la conversación completa
- [ ] Cambia la segunda respuesta para que también esté mal. ¿Qué muestra el programa al final?
- [ ] Edita el prompt sin abrir `main.py`

Ritmo sugerido: 10 minutos para el modelo de datos, 10 para el segundo intento y 10 para los cambios y las preguntas.

---

## Comprobad juntos

```text
Attempt 1: Input should be 'EASY', 'MEDIUM' or 'HARD'
Attempt 2: Recipe(name='Potato omelette', minutes=40, level='MEDIUM')
```

- [ ] El error dice qué valores se aceptan, y es justo lo que el modelo necesita
- [ ] El tercer intento no existe: el bucle tiene un tope

---

## Preguntas para debatir

1. ¿Qué debería hacer la app cuando fallan los dos intentos?
2. ¿Una ficha válida es siempre una ficha correcta?
3. ¿Qué ganamos si el nombre del archivo dice su versión?
