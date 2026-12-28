# La carta que cuesta dinero (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `llm-fundamentals-labs`. Usa el mismo hábito en otra historia: predecir, medir y comparar. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un restaurante envía su carta a un modelo de lenguaje en cada pregunta de un cliente. Los mismos datos se pueden escribir de varias formas. ¿Cuál es la más barata?

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Solo tokens y coste. No hay temperatura, contexto ni etiquetas.
- Ninguna llamada a un modelo, así que no hace falta clave.

---

## Qué construir

Instálalo con `uv add tiktoken`. Ejecútalo una vez antes de la clase: la primera vez descarga su vocabulario.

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

- [ ] Pide al grupo que ordene las tres versiones de más barata a más cara antes de ejecutarlo
- [ ] Imprime los tres textos y buscad qué se repite en cada línea
- [ ] Añade diez platos y predecid qué versión crece más

Ritmo sugerido: 8 minutos para las predicciones, 12 para el código y 10 para los cambios y las preguntas.

---

## Comprobad juntos

```text
Indented JSON: 193 characters, 63 tokens, $3.15
Compact JSON: 102 characters, 33 tokens, $1.65
Plain lines: 46 characters, 21 tokens, $1.05
```

- [ ] Las tres versiones tienen la misma información y no cuestan lo mismo
- [ ] Los nombres de las claves se pagan en cada plato

---

## Preguntas para debatir

1. ¿Cuándo elegirías una versión que no sea la más barata?
2. ¿Qué pasa con el coste si la carta se envía otra vez en cada mensaje de una conversación?
3. ¿Por qué este recuento es solo una estimación para otros modelos?
