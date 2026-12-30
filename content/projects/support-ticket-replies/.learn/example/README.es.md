# El descuento del cine (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `support-ticket-replies`. Usa las mismas ideas en otra historia: un mensaje ambiguo, las preguntas, las comprobaciones que primero fallan y después el código. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

La dirección de un cine escribe: "Queremos un descuento para jóvenes. Algo que esté bien, y los niños pequeños no pagan, claro. Para este fin de semana."

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Una función y tres requisitos.
- No hay modelo, coste ni tests de verdad con pytest.
- La nota solo se comenta, no se escribe.

---

## Qué construir

No hay que instalar nada ni hace falta clave.

Primero, el grupo hace preguntas y tú respondes como la dirección del cine: joven es **menor de 26**, la entrada cuesta **6 euros en lugar de 9**, y un niño pequeño es **menor de 3**. Después escribid las comprobaciones, antes que el código:

```python
def price(age):
    raise NotImplementedError


CHECKS = [
    ("R1: under 26, 6 euros", 25, 6),
    ("R2: 26 or more, 9 euros", 26, 9),
    ("R3: under 3, free", 2, 0),
]

for name, age, expected in CHECKS:
    try:
        result = "ok" if price(age) == expected else f"wrong: {price(age)}"
    except NotImplementedError:
        result = "not done yet"
    print(f"{name} | {result}")
```

Y ahora, el código que podría escribir un agente si leyera el mensaje demasiado deprisa. Cambia solo la función:

```python
def price(age):
    if age < 26:
        return 6
    return 9
```

- [ ] Escribe las preguntas del grupo antes de dar ningún número
- [ ] Ejecuta la primera versión: todo está `not done yet`
- [ ] Cambia la función, ejecútala otra vez y pregunta qué falta en el código
- [ ] Arreglad el código. Nadie toca las comprobaciones

Ritmo sugerido: 8 minutos para las preguntas, 5 para las comprobaciones y 12 para el código y el debate.

---

## Comprobad juntos

Antes del código:

```text
R1: under 26, 6 euros | not done yet
R2: 26 or more, 9 euros | not done yet
R3: under 3, free | not done yet
```

Después del código:

```text
R1: under 26, 6 euros | ok
R2: 26 or more, 9 euros | ok
R3: under 3, free | wrong: 6
```

- [ ] La tercera comprobación encontró algo que el mensaje sí decía y el código olvidó
- [ ] Para arreglarlo cambia la función, no la lista de comprobaciones

---

## Preguntas para debatir

1. El agente propone cambiar R3 a 6 euros, "así todo está ok". ¿Qué le respondes?
2. ¿Qué pregunta no hizo nadie? Por ejemplo, ¿cómo sabe el cine la edad?
3. Si el descuento le cuesta al cine 200 euros a la semana, ¿qué número te diría que vale la pena?
