# Limpiar un programa en grupo (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-code-cleanup`. El grupo lee los avisos de un programa pequeño, los arregla uno a uno y hace un commit por cada tipo de cambio. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un teatro calcula el precio de un grupo de entradas. El programa funciona, pero nadie quiere leerlo.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Un archivo en lugar de dos proyectos.
- Pocos avisos de cada tipo.

---

## Qué construir

`main.py`, antes:

```python
import os
from datetime import date
import json

def GroupPrice(people, price):
    discount = 0.8 if people >= 10 else 1  # groups of ten people or more pay only eighty percent
    return people * price * discount

print(GroupPrice(12, 20))
```

`main.py`, después:

```python
GROUP_SIZE = 10
GROUP_DISCOUNT = 0.8


def group_price(people: int, price: float) -> float:
    """Return the total price. From 10 people, the group pays 80%."""
    discount = GROUP_DISCOUNT if people >= GROUP_SIZE else 1
    return people * price * discount


print(group_price(12, 20))
```

- [ ] Ejecuta `ruff check --statistics` con las reglas del proyecto y clasificad los avisos: ¿cuáles podrían ser un error real?
- [ ] Arregla los seguros con `--fix` y leed el `git diff`
- [ ] Escribe dos docstrings: uno que repite el nombre y otro que responde a una pregunta
- [ ] Añade los type hints, llama a `group_price("12", 20)` y ejecuta pyright

Ritmo sugerido: 8 minutos para los avisos, 12 para los cambios, 10 para los tipos y las preguntas.

---

## Comprobad juntos

```text
192.0
```

- [ ] Las dos versiones muestran el mismo resultado
- [ ] Con `group_price("12", 20)`, pyright encuentra el error sin ejecutar el programa

---

## Preguntas para conversar

1. ¿Qué avisos aceptarías en un programa que vas a usar una sola vez?
2. ¿Por qué es mejor hacer un commit antes de ejecutar `--fix`?
3. ¿Qué explica la constante `GROUP_SIZE` que no explicaba el comentario?
