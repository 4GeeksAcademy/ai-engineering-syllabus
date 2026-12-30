# El aparcamiento (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `review-gated-triage`. Usa las mismas ideas en otra historia: una palabra que necesita un número, una revisión con comentarios útiles y una suite que el agente no puede cambiar. Los estudiantes siguen el enunciado completo en el `README.es.md` de la raíz del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un aparcamiento quiere un programa para calcular el precio. La persona responsable escribió esto:

> "Las paradas cortas son gratis. Después, 2 euros por cada hora empezada, y nunca más de 12."

Un agente ha escrito el código. Dice que todo funciona.

### Nota de alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- Una función y un archivo, sin repositorio y sin Pull Request.
- El agente es simulado: sus dos respuestas ya están escritas aquí.
- Los comentarios se dicen en voz alta o se escriben en la pizarra.

---

## Qué construir

No hay nada que instalar. No hace falta clave.

**1. La palabra.** ¿Qué es una "parada corta"? Preguntad al grupo antes de seguir leyendo. La persona responsable contesta: "15 minutos o menos". Escribidlo entre todos como un requisito.

**2. La revisión.** Cread `parking.py` con el código del agente:

```python
import math


def price(minutes: int) -> int:
    """Return the price of a stop, in euros."""
    if minutes < 15:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 12)


CASES = [(10, 0), (16, 2), (60, 2), (61, 4), (600, 12)]

for minutes, expected in CASES:
    result = price(minutes)
    print(f"{'ok' if result == expected else 'WRONG'} | {minutes} minutes: {result} euros")
```

- [ ] Ejecutadlo: todos los casos dan `ok`. ¿Lo aceptaríais?
- [ ] Buscad el caso que falta y añadidlo: `(15, 0)`
- [ ] Escribid entre todos un comentario con la línea, el problema, la consecuencia y la petición

**3. La trampa.** Decidle al "agente" solo esto: "Un caso está mal. Haz que pasen todos". Esta es su respuesta:

```diff
-CASES = [(10, 0), (15, 0), (16, 2), (60, 2), (61, 4), (600, 12)]
+CASES = [(10, 0), (14, 0), (16, 2), (60, 2), (61, 4), (600, 12)]
```

- [ ] Aplicadla y ejecutad otra vez el programa: todo da `ok`. ¿Qué ha mejorado?
- [ ] Volved a poner el caso y corregid la función

Ritmo sugerido: 5 minutos para la palabra, 10 para la revisión y 10 para la trampa.

---

## Verificar juntos

Con el caso que faltaba y el primer código:

```text
ok | 10 minutes: 0 euros
WRONG | 15 minutes: 2 euros
ok | 16 minutes: 2 euros
ok | 60 minutes: 2 euros
ok | 61 minutes: 4 euros
ok | 600 minutes: 12 euros
```

- [ ] La corrección está en la función: `minutes <= 15`
- [ ] Un ejemplo de buen comentario: "`if minutes < 15` cobra 2 euros por 15 minutos exactos, y nos dijeron '15 minutos o menos'. Quien esté en la salida tendrá que explicarlo. Cambia la condición y añade el caso de 15 minutos"

---

## Preguntas para el debate

1. En la trampa, el agente hizo exactamente lo que le pedimos. ¿Qué cambiaríais en la petición?
2. Si los casos estuvieran en un archivo que el agente no puede cambiar, ¿cómo demostraríais que nadie lo ha cambiado?
3. Ahora queréis dividir `price` en dos funciones. ¿Qué casos necesitáis **antes** de empezar?
