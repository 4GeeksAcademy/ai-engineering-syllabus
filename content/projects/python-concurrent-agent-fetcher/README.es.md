# Consulta concurrente de agentes en Python

<!-- hide -->

Por [@ehiber](https://github.com/ehiber) y [otros contribuidores](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors) en [4Geeks Academy](https://4geeks.com/)

[![build by developers](https://img.shields.io/badge/build_by-Developers-blue)](https://4geeks.com)
[![4Geeks Academy](https://img.shields.io/twitter/follow/4geeksacademy?style=social&logo=x)](https://x.com/4geeksacademy)

_These instructions are [available in English](./README.md)._

**Antes de empezar**: 📗 [Lee las instrucciones](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion) sobre cómo iniciar un proyecto de programación.

> ¡Te necesitamos! Estos ejercicios se construyen y mantienen en colaboración con personas como tú. Si encuentras algún error 🐞 o falta de ortografía, por favor contribuye y/o repórtalo.

<!-- endhide -->

---

## 🎯 Tu reto

Kelvia atiende tickets de soporte de tiendas online. Sus 20 agentes están repartidos en equipos, como Devoluciones o Facturación, y la lista de quién trabaja en cada equipo está en un servicio interno: el **directorio de agentes**.

Raquel, que dirige el equipo de soporte, necesita esa lista para un informe. Su programa actual pregunta al directorio por un agente, espera la respuesta y entonces pregunta por el siguiente. Tarda demasiado, y algunas respuestas parece que no llegan nunca.

> "Necesito el **nombre y el equipo** de los 20 agentes. El directorio responde lento, pero puede atender varias preguntas a la vez, así que no me hagas esperarlas una por una.
>
> Tampoco las pidas todas de golpe: otras personas usan ese servicio. **Cinco a la vez, como máximo.**
>
> Si un agente tarda **más de 2 segundos**, sigue adelante y dime cuál falta. Prefiero 17 respuestas ahora que un programa que se para.
>
> Y enséñame cuánto tiempo ahorramos. Si no es mucho, me quedo con el programa de antes."

### Lo que verá Raquel

```text
=== Agent Directory ===
AGT-01 | Ana Ruiz | Returns
AGT-02 | Ben Okafor | Billing
AGT-03 | Carla Mendes | Technical
AGT-04 | David Kim | Deliveries
AGT-05 | Elena Popova | Returns
AGT-06 | no answer after 2 s
AGT-07 | Greta Lind | Technical
AGT-08 | Hugo Torres | Deliveries
AGT-09 | Irene Costa | Returns
AGT-10 | Jonas Weber | Billing
AGT-11 | Karima Said | Technical
AGT-12 | Leo Martin | Deliveries
AGT-13 | no answer after 2 s
AGT-14 | Nico Ferrari | Billing
AGT-15 | Olga Novak | Technical
AGT-16 | Pablo Vidal | Deliveries
AGT-17 | Quinn Murphy | Returns
AGT-18 | no answer after 2 s
AGT-19 | Samir Aziz | Technical
AGT-20 | Tessa Bakker | Deliveries

Answered: 17 of 20
No answer: AGT-06, AGT-13, AGT-18

One by one: 12.1 s
Up to 5 at the same time: 3.4 s
3.6 times faster
```

**Tus tiempos serán un poco distintos.** Lo que importa es la comparación entre ellos. Los tres agentes sin respuesta son siempre los mismos.

Raquel decide hoy con qué programa se queda. Enséñale la diferencia.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya está todo instalado.

3. Instala **httpx**, la librería que hace las peticiones:

   ```bash
   uv add httpx
   ```

4. Descarga el directorio de agentes. Es un pequeño servidor que funciona en tu ordenador, así que no necesitas una cuenta ni una clave. Si el comando no funciona, abre el enlace en tu navegador y guarda el archivo:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl -o mock_api.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-concurrent-agent-fetcher/mock_api.py
   ```

   En PowerShell:

   ```powershell
   curl.exe -o mock_api.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-concurrent-agent-fetcher/mock_api.py
   ```

5. Enciende el directorio y **deja esa terminal abierta**:

   ```bash
   uv run mock_api.py
   ```

   ```text
   Agent directory ready at http://127.0.0.1:8000/agents/AGT-01
   Press Ctrl+C to stop it
   ```

6. Abre `main.py` y reemplaza su contenido por este código:

   ```python
   import asyncio

   import httpx

   API_URL = "http://127.0.0.1:8000"


   async def main():
       print("=== Agent Directory ===")
       async with httpx.AsyncClient(base_url=API_URL) as client:
           response = await client.get("/agents/AGT-01")
           print(response.json())


   asyncio.run(main())
   ```

7. Abre una **segunda terminal** y ejecuta tu programa. Ya funciona: pregunta por un agente.

   ```bash
   uv run main.py
   ```

   ```text
   === Agent Directory ===
   {'agent_id': 'AGT-01', 'name': 'Ana Ruiz', 'team': 'Returns'}
   ```

### Qué hace este código

| Código | Qué significa |
| ------ | ------------- |
| `httpx.AsyncClient(base_url=API_URL)` | El objeto que hace las peticiones. Todas empiezan con la misma dirección |
| `async with ... as client:` | Como el `with` que usas para abrir archivos: cierra el cliente al terminar |
| `await client.get("/agents/AGT-01")` | Pregunta por un agente y espera. Mientras tanto, Python puede hacer otras tareas |
| `response.json()` | Convierte la respuesta en un diccionario |

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Su trabajo |
| ------- | ---------- |
| `mock_api.py` | El directorio de agentes. Ya está escrito: no lo cambies |
| `models.py` | La dataclass `FetchResult` |
| `fetcher.py` | Preguntar al directorio: por un agente, por todos uno a uno y por todos a la vez |
| `main.py` | Medir las dos formas y mostrar el informe |

Trabaja por etapas. Cada una te deja con un programa que funciona, así que pruébalo antes de seguir.

### Etapa 1: Un agente, un resultado

- [ ] En `models.py`, crea la dataclass `FetchResult` con estos campos:

  | Campo | Tipo | Contenido |
  | ----- | ---- | --------- |
  | `agent_id` | `str` | El ID por el que preguntaste |
  | `name` | `str \| None` | El nombre, o `None` si no hubo respuesta |
  | `team` | `str \| None` | El equipo, o `None` si no hubo respuesta |
  | `seconds` | `float` | Cuánto tardó esa petición |
  | `timed_out` | `bool` | `True` si no hubo respuesta a tiempo |

- [ ] En `fetcher.py`, escribe `fetch_agent(client, agent_id)`. Pregunta por un agente y devuelve un `FetchResult`
- [ ] Mide los segundos con `time.perf_counter`

**Resultado esperado** al mostrar el resultado de `AGT-01`. Tus segundos serán distintos:

```text
FetchResult(agent_id='AGT-01', name='Ana Ruiz', team='Returns', seconds=0.31, timed_out=False)
```

### Etapa 2: Los 20 agentes, uno a uno

- [ ] Crea la lista de IDs, de `AGT-01` a `AGT-20`
- [ ] Escribe `fetch_one_by_one(client, agent_ids)`. Devuelve una lista de `FetchResult`, en el mismo orden
- [ ] Mide el tiempo total

**Resultado esperado:** 20 resultados, en unos 18 segundos. Tres agentes tardan 4 segundos cada uno: `AGT-06`, `AGT-13` y `AGT-18`.

### Etapa 3: Dejar de esperar a los 2 segundos

- [ ] Añade el timeout (tiempo máximo de espera) a `fetch_agent`

Cuando se acaba el tiempo, httpx lanza un error llamado `httpx.TimeoutException`. Esta es la estructura que lo captura para que el programa pueda seguir. Pon tu código en ella:

```python
    try:
        response = await client.get(f"/agents/{agent_id}", timeout=2)
    except httpx.TimeoutException:
        # Python comes here when 2 seconds go by without an answer.
        # Return a FetchResult without name or team, and with timed_out=True.
        ...
    # Python comes here when there was an answer.
```

**Resultado esperado:** el programa termina en unos 12 segundos. 17 agentes tienen nombre y equipo, y 3 tienen `timed_out=True`.

### Etapa 4: Hasta cinco a la vez

- [ ] Escribe `fetch_all(client, agent_ids, limit=5)` con `asyncio.gather` y un `asyncio.Semaphore`
- [ ] Devuelve los resultados en el mismo orden que los IDs

**Resultado esperado:** los mismos 20 resultados, en 3 o 4 segundos.

### Etapa 5: El informe

- [ ] Muestra cada agente con su nombre y su equipo, o `no answer after 2 s`
- [ ] Muestra cuántos respondieron y cuáles no
- [ ] Muestra los dos tiempos y cuántas veces más rápida es la segunda forma

**Resultado esperado:** la sesión completa que aparece en el reto.

### Comprueba tu trabajo

- [ ] Cambia el límite de 5 a 1: las dos formas tardan casi lo mismo. Después vuelve a poner 5
- [ ] Ejecuta el programa 3 veces: los agentes sin respuesta no cambian

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: funciones, módulos, colecciones, type hints, dataclasses y `asyncio`. Esta página explica lo demás.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Si no responde **ninguno** de los 20 agentes, o ves `ConnectError`, el directorio no está encendido. Vuelve al paso 5 del inicio.
>
> Nota: Si el tiempo no mejora en la etapa 4, busca un `await` dentro de un bucle. Espera cada respuesta antes de hacer la siguiente pregunta.
>
> Nota: `asyncio.gather` devuelve los resultados en el orden en que le diste las tareas, no en el orden en que terminan.

---

## ✅ Qué vamos a evaluar

- [ ] El programa se ejecuta con `uv run main.py` mientras el directorio está encendido, y `httpx` está en `pyproject.toml`
- [ ] El informe tiene los 20 agentes en orden: 17 con nombre y equipo, y 3 sin respuesta
- [ ] Un timeout no detiene el programa ni pierde las demás respuestas
- [ ] Nunca hay más de 5 peticiones a la vez
- [ ] La versión concurrente es al menos 2 veces más rápida que la que va uno a uno
- [ ] `fetch_agent` y `fetch_all` devuelven objetos `FetchResult`, con type hints

> Nota: Los segundos exactos no se evalúan, porque cambian en cada ordenador.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus cuatro archivos de Python, `pyproject.toml` y `uv.lock`.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add concurrent agent fetcher"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
