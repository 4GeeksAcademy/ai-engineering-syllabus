# La receta con un precio mal escrito (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-incident-processor-hardening`. Usa las mismas ideas en otra historia: una línea mala que se salta, un problema que detiene el programa y un log. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una pastelería calcula el coste de una tarta a partir de una lista de ingredientes. Un precio está mal escrito y hoy el programa muestra un traceback en lugar de un coste.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Los datos están en el código, no en un archivo.
- Un motivo para saltar una línea en lugar de tres.
- El log va a la pantalla, como texto.

---

## Qué construir

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)

LINES = ["flour,1.20", "butter,2.50", "sugar,one euro", "eggs,1.80"]


def read_prices(lines):
    if not lines:
        raise ValueError("The recipe has no ingredients")
    prices = {}
    for number, line in enumerate(lines, start=1):
        name, price = line.split(",")
        try:
            prices[name] = float(price)
        except ValueError:
            logging.warning("line %s skipped: the price is not a number", number)
    return prices


for recipe in (LINES, []):
    try:
        prices = read_prices(recipe)
        print(f"Cost: {sum(prices.values()):.2f} with {len(prices)} ingredients")
    except ValueError as error:
        logging.error("stopped: %s", error)
```

- [ ] Empieza sin ningún `try` y leed juntos el traceback: qué línea, qué valor, qué error
- [ ] Añade el `try/except` interior. Pregunta por qué está dentro del bucle
- [ ] Añade el `raise` y el `except` que lo muestra
- [ ] Cambia `except ValueError` por `except Exception`, escribe `pricess[name]` por error y mira qué ocurre

Ritmo sugerido: 8 minutos para el traceback, 12 para las dos formas de reaccionar, 10 para `except Exception` y las preguntas.

---

## Comprobad juntos

```text
WARNING line 3 skipped: the price is not a number
Cost: 5.50 with 3 ingredients
ERROR stopped: The recipe has no ingredients
```

- [ ] Una línea mala no hace perder las demás
- [ ] Una receta vacía no cuesta 0: es un error

---

## Preguntas para conversar

1. Ahora el coste es menor que el real. ¿Quién debería saberlo y cómo?
2. ¿Por qué el log dice el número de la línea y no su contenido?
3. ¿Qué errores preferirías no capturar?
