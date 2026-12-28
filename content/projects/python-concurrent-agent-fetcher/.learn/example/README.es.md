# Estaciones meteorológicas lentas (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-concurrent-agent-fetcher`. Usa las mismas ideas en otra historia: varias esperas, una demasiado larga y un límite. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un refugio de montaña pregunta la temperatura a cuatro estaciones meteorológicas antes de abrir la ruta. Una de ellas casi nunca responde a tiempo.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- 4 estaciones en lugar de 20.
- `asyncio.sleep` en lugar de peticiones reales, así que no hay servidor ni httpx.
- `asyncio.timeout` en lugar del timeout de httpx.

---

## Qué construir

```python
import asyncio
from time import perf_counter

STATIONS = {"North": 0.3, "Lake": 0.2, "Summit": 3, "Valley": 0.4}


async def read_station(name, delay):
    try:
        async with asyncio.timeout(1):
            await asyncio.sleep(delay)
            return f"{name}: ok"
    except TimeoutError:
        return f"{name}: no answer"


async def main():
    start = perf_counter()
    for name, delay in STATIONS.items():
        print(await read_station(name, delay))
    print(f"One by one: {perf_counter() - start:.1f} s")

    start = perf_counter()
    results = await asyncio.gather(*[read_station(name, delay) for name, delay in STATIONS.items()])
    print(results)
    print(f"All at once: {perf_counter() - start:.1f} s")


asyncio.run(main())
```

- [ ] Pide al grupo que prediga los dos tiempos antes de ejecutarlo
- [ ] Quita el `try/except` y ejecútalo otra vez: una estación lenta hace perder las demás respuestas
- [ ] Añade un `Semaphore(2)` y predice el nuevo tiempo

Ritmo sugerido: 8 minutos para una por una, 12 para `gather` y el timeout, 10 para el límite y las preguntas.

---

## Comprobad juntos

```text
North: ok
Lake: ok
Summit: no answer
Valley: ok
One by one: 1.9 s
['North: ok', 'Lake: ok', 'Summit: no answer', 'Valley: ok']
All at once: 1.0 s
```

- [ ] Una por una es la suma de las esperas: 0.3 + 0.2 + 1 + 0.4
- [ ] Todas a la vez es la espera más larga

---

## Preguntas para conversar

1. ¿Por qué la versión concurrente tarda 1 segundo y no 0.4?
2. ¿Qué cambia si el timeout está fuera de `read_station`?
3. ¿Por qué pondrías un límite, si sin él es más rápido?
