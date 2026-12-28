# Tests para la tarifa de un parking (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-incident-processor-tests`. Usa las mismas ideas en otra historia: casos con `parametrize`, límites, un error y un bug que la suite debe detectar. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un parking cobra 2 euros por hora. Los primeros 30 minutos son gratis y un día nunca cuesta más de 15 euros. La función funciona, pero nadie se atreve a tocarla.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Una función en lugar de seis módulos.
- Sin archivos, red ni código asíncrono.

---

## Qué construir

`parking.py`:

```python
def parking_fee(minutes):
    if minutes < 0:
        raise ValueError("The minutes cannot be negative")
    if minutes <= 30:
        return 0
    return min(minutes / 60 * 2, 15)
```

`test_parking.py`:

```python
import pytest

from parking import parking_fee


@pytest.mark.parametrize("minutes, fee", [(0, 0), (30, 0), (60, 2), (90, 3), (450, 15), (900, 15)])
def test_fee(minutes, fee):
    assert parking_fee(minutes) == fee


def test_negative_minutes_are_an_error():
    with pytest.raises(ValueError, match="negative"):
        parking_fee(-1)
```

- [ ] Empieza con un solo test para 60 minutos. Cambia `<=` por `<` en la función: el test no se da cuenta
- [ ] Pide al grupo los casos que faltan y añádelos con `parametrize`
- [ ] Repite el cambio: ahora falla un caso. Leed juntos cuál

Ritmo sugerido: 8 minutos para el primer test, 12 para los casos y los límites, 10 para los bugs y las preguntas.

---

## Comprobad juntos

| Cambio en la función | Caso que falla |
| -------------------- | -------------- |
| `<= 30` pasa a ser `< 30` | 30 minutos |
| `15` pasa a ser `20` | 450 minutos no lo nota, 900 sí |
| Se borra el primer `if` | Minutos negativos |

---

## Preguntas para conversar

1. ¿Por qué 30 y 31 minutos son más útiles que 10 y 200?
2. ¿Qué caso añadirías para 31 minutos y cómo calcularías el valor esperado?
3. Si todos los tests pasan, ¿la función es correcta?
