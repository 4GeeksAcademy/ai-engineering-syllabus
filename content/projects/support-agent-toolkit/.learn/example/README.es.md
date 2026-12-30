# La oficina de objetos perdidos (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `support-agent-toolkit`. Usa las mismas ideas en otra historia: una skill que adivina, la misma skill cuando pregunta y una descripción que se activa para lo que no es. Los estudiantes siguen el enunciado completo en el `README.es.md` de la raíz del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

La oficina de objetos perdidos de una estación de tren tiene una skill para registrar los objetos que la gente encuentra. La primera versión es esta:

```text
---
name: register-object
description: Ayuda con los objetos perdidos.
---

Registra el objeto con su fecha, su lugar y su valor.
```

Ayer registró un paraguas con un valor de 15 euros. Nadie había dicho cuánto costaba.

### Nota de alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Una skill, sin comando y sin skill pública.
- El grupo simula la activación: no hace falta un agente real.
- No hay evaluaciones ni Pull Request.

---

## Qué construir

No hay nada que instalar. No hace falta clave.

Primero, el grupo dice qué datos tuvo que inventar el agente. Después, reescribid la skill entre todos:

```text
---
name: register-object
description: Registra un objeto que alguien ha encontrado en la estación. Úsala cuando una persona traiga algo o diga que lo ha encontrado. No la uses para buscar un objeto que alguien ha perdido.
---

Entradas, todas de la persona: qué es, dónde estaba y cuándo. El valor no se escribe nunca: lo decide una persona.

1. Si falta una entrada, pregúntala y espera.
2. Añade una línea a `objects.csv`.

Resultado: una línea, `object,place,date`.

Criterios de aceptación: la línea solo tiene lo que dijo la persona.

Si el objeto es un documento con un nombre, no copies el nombre. Escribe "document" y avisa a la persona responsable.
```

Ahora, la mitad del grupo es el agente. Solo ve la **descripción**. La otra mitad lee estas peticiones, y el "agente" dice si abriría la skill:

```python
REQUESTS = [
    ("I found these keys on platform 3", True),
    ("Somebody left a green suitcase on the 9:40 train", True),
    ("I lost my umbrella yesterday. Do you have it?", False),
]

ANSWERS = [True, True, True]  # What the group said with the first description

for (request, expected), answer in zip(REQUESTS, ANSWERS):
    result = "ok" if answer == expected else "change the description"
    print(f"{result} | {request}")
```

- [ ] Hacedlo primero con "Ayuda con los objetos perdidos." y escribid las respuestas en `ANSWERS`
- [ ] Repetidlo con la descripción nueva
- [ ] Añadid una petición del grupo que sea difícil de decidir

Ritmo sugerido: 7 minutos para encontrar lo inventado, 8 para la skill nueva y 10 para la activación.

---

## Verificar juntos

Con la primera descripción, el grupo suele responder "sí" a todo:

```text
ok | I found these keys on platform 3
ok | Somebody left a green suitcase on the 9:40 train
change the description | I lost my umbrella yesterday. Do you have it?
```

- [ ] La tercera petición habla de un objeto perdido, pero necesita otra tarea
- [ ] Para arreglarlo cambia la descripción. Los pasos no, porque el agente todavía no los ha leído

---

## Preguntas para el debate

1. El agente propone: "El paraguas costará unos 15 euros. ¿Es correcto?" ¿Por qué sigue siendo un problema, aunque pregunte?
2. ¿Haríais lo mismo con un comando, `/register-object`? ¿Qué ganaríais y qué perderíais?
3. Encontráis una skill pública llamada `lost-and-found`, con 20.000 instalaciones. ¿Qué leéis primero?
