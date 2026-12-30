# La máquina de café (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 20 minutos) para `specs-and-ears-drills`. Usa las mismas ideas en otra historia: de una frase vaga a un requisito, qué puede comprobar un programa y qué solo puede comprobar una persona. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una oficina va a encargar una máquina de café. Quien la pide solo escribió una frase: "El café debería estar bueno." La fábrica construirá exactamente lo que está escrito.

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Tres patrones en lugar de cinco, y ninguna tarea.
- El corrector tiene 5 palabras vagas.
- No hay alcance, cambio ni revisión en un archivo.

---

## Qué construir

No hay que instalar nada ni hace falta clave.

```python
import re

VAGUE = ["fast", "nice", "easy", "should", "good"]
REQUIREMENTS = [
    "The coffee should be good.",
    "When a person pays, the machine shall serve the coffee in 40 seconds or less.",
    "If there is no milk, then the machine shall turn off the buttons that need it.",
    "When a person pays, the machine shall explode.",
]


def problems(text):
    found = [word for word in VAGUE if re.search(rf"\b{word}\b", text)]
    if text.count("shall") != 1:
        found.append("it needs one shall")
    return found


for text in REQUIREMENTS:
    print(f"{problems(text) or 'ok'} | {text}")
```

- [ ] Antes de ejecutarlo, pregunta al grupo qué podría construir la fábrica con "The coffee should be good"
- [ ] Escribid juntos dos requisitos, uno con `When` y otro con `If`. Después comparadlos con los del programa
- [ ] Ejecuta el programa y pregunta cuál de las cuatro líneas les preocupa

Ritmo sugerido: 5 minutos para la primera frase, 8 para escribir y 7 para el resultado.

---

## Comprobad juntos

```text
['should', 'good', 'it needs one shall'] | The coffee should be good.
ok | When a person pays, the machine shall serve the coffee in 40 seconds or less.
ok | If there is no milk, then the machine shall turn off the buttons that need it.
ok | When a person pays, the machine shall explode.
```

- [ ] La primera tiene tres problemas de forma
- [ ] La última tiene una forma perfecta, y nadie querría esa máquina
- [ ] Así que el programa comprueba la forma, y una persona comprueba la idea

---

## Preguntas para debatir

1. ¿Quién decide que 40 segundos está bien: la fábrica o la oficina?
2. ¿Qué falta en el requisito de la leche? ¿Qué ve una persona en la máquina?
3. Mañana piden también té. ¿Cambias primero la máquina o los requisitos?
