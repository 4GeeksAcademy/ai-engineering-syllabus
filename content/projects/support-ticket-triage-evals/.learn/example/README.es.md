# La guía del museo (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `support-ticket-triage-evals`. Usa las mismas ideas en otra historia: un golden set pequeño, dos versiones y una decisión. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un museo tiene una guía que dice a cada visitante a qué sala ir. Alguien reescribió su prompt y dice que ahora es mejor. El museo tiene 5 preguntas con su sala correcta.

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- 5 casos en lugar de 10, y una sola cosa que comprobar.
- Las respuestas están guardadas, así que no hay llamadas y todo el mundo ve los mismos números.
- No hay coste, latencia ni streaming.

---

## Qué construir

No hay que instalar nada ni hace falta clave.

```python
golden = {
    "Where are the mummies?": "EGYPT",
    "I want to see dinosaurs": "FOSSILS",
    "Is there anything about pharaohs?": "EGYPT",
    "My daughter loves volcanoes": "EARTH",
    "Where can I see stones that shine?": "EARTH",
}
answers = {
    "v1": ["EGYPT", "FOSSILS", "EGYPT", "FOSSILS", "FOSSILS"],
    "v2": ["EGYPT", "FOSSILS", "FOSSILS", "EARTH", "EARTH"],
}


def right(version):
    return [answer == room for answer, room in zip(answers[version], golden.values())]


for version in answers:
    print(f"{version}: {sum(right(version))} of {len(golden)}")

for question, before, after in zip(golden, right("v1"), right("v2")):
    if before != after:
        print(f"{'Fixed' if after else 'Broken'}: {question}")
```

- [ ] Muestra solo las dos puntuaciones y pregunta al grupo qué versión publicaría
- [ ] Después muestra los casos que cambiaron y pregunta otra vez
- [ ] Escribid una pregunta más para el golden set, difícil a propósito

Ritmo sugerido: 8 minutos para las puntuaciones, 12 para los casos que cambiaron y 10 para la pregunta nueva y el debate.

---

## Comprobad juntos

```text
v1: 3 of 5
v2: 4 of 5
Broken: Is there anything about pharaohs?
Fixed: My daughter loves volcanoes
Fixed: Where can I see stones that shine?
```

- [ ] La versión nueva acierta una más y ha estropeado una pregunta que funcionaba
- [ ] Con 5 casos, una más es una diferencia muy pequeña

---

## Preguntas para debatir

1. Si las momias son la sala más visitada, ¿cambia tu decisión?
2. ¿Qué pasaría si una de las 5 preguntas estuviera dentro del prompt?
3. ¿Cuántos casos necesitarías para tener más seguridad?
