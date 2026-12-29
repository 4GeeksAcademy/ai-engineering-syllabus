# Los pedidos de la panadería (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 20 minutos) para `rules-from-code`. Usa las mismas ideas en otra historia: leer el código, escribir una regla que se pueda comprobar y aplicarla a un cambio. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una panadería tiene un programa pequeño para sus pedidos. Un agente ayuda a escribirlo, y su `AGENTS.md` tiene cinco reglas. En la panadería dicen que el agente no las cumple, pero nadie sabe decir cuál.

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Un archivo y cinco reglas, en lugar de siete módulos y cuarenta reglas.
- El grupo hace la revisión en conjunto, así nadie tiene que buscar pareja.
- Aquí el agente no escribe nada.

---

## Qué construir

No hay que instalar nada ni hace falta clave.

```python
PRICES_CENTS = {"bread": 180, "cake": 1450}


def total_cents(order):
    return sum(PRICES_CENTS[name] * units for name, units in order.items())


def ticket(customer, order):
    try:
        return f"{customer}: {total_cents(order)} cents"
    except KeyError:
        return f"{customer}: 0 cents"


print(ticket("Ada", {"bread": 2, "cake": 1}))
print(ticket("Leo", {"pizza": 3}))
```

Las reglas de la panadería:

1. Escribe buen código.
2. Los nombres de los importes terminan en `_cents`.
3. Muestra los precios de una forma bonita.
4. Ten cuidado con los errores.
5. El agente debe dar los buenos días.

Y un cambio que propone el agente:

```diff
+DELIVERY = 3.5
+
+def delivery_ticket(customer, order):
+    return f"{customer}: {total_cents(order) + DELIVERY} cents"
```

- [ ] Ejecuta el programa y pregunta qué está mal en el ticket de Leo
- [ ] Pide al grupo que aplique las cinco reglas al cambio, cada persona por su cuenta. Después comparad las respuestas
- [ ] Reescribid juntos la regla 4, con el ticket de Leo como prueba

Ritmo sugerido: 5 minutos para el código, 8 para la revisión y 7 para la regla nueva.

---

## Comprobad juntos

```text
Ada: 1810 cents
Leo: 0 cents
```

- [ ] El pedido de Leo tiene un producto que no existe, y el programa lo oculta
- [ ] Con la regla 2, todo el mundo da la misma respuesta: `DELIVERY` no la cumple
- [ ] Con las reglas 1, 3 y 4 hay respuestas distintas. Nadie se equivoca: fallan las reglas

Una posible regla 4: "Si un producto no está en `PRICES_CENTS`, el programa se detiene con el nombre del producto. Nunca muestra 0."

---

## Preguntas para debatir

1. La regla 5 se puede comprobar. ¿Es suficiente para mantenerla?
2. La regla 2 encontró un problema con el nombre. ¿Qué otro problema tiene `3.5`?
3. Si el agente no cumple una regla buena, ¿qué harías después?
