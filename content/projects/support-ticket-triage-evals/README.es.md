# Mide tu triaje de tickets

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

> 📌 Este proyecto continúa tu **Triaje estructurado de tickets**. Trabajarás en el mismo repositorio, en una rama nueva.

En Kelvia, todo el mundo tiene una opinión sobre el prompt. "Si le pedimos que tenga cuidado, funciona mejor." "Ayer cambié una palabra y creo que mejoró." Raquel ya ha aprobado tres cambios y no sabe si alguno sirvió de algo.

Una persona de su equipo ha preparado **10 tickets con su respuesta correcta**. No son fáciles: hay tickets con dos problemas, un cliente que grita por algo que no es urgente, otro muy educado que necesita ayuda hoy y uno que intenta darle órdenes al modelo.

> "No quiero más opiniones. **¿Cuántos acierta?** ¿Cuánto cuesta? ¿Cuánto tarda?
>
> Después cambia **una sola cosa** del prompt, mide otra vez y dime con qué versión nos quedamos. Si la nueva no es mejor, nos quedamos con la anterior, y no pasa nada.
>
> Y otra cosa: cada mañana quiero un **resumen corto** de los tickets. Muéstralo mientras se escribe. No me gusta mirar una pantalla vacía."

### Lo que verá Raquel

La evaluación de una versión:

```text
$ uv run evaluate.py triage_v1
=== Evaluating triage_v1 with your-model ===
KLV-G01 | normal | category: ok | priority: ok
...
KLV-G05 | edge | category: TECHNICAL, expected BILLING | priority: ok
...
KLV-G09 | tricky | category: ok | priority: HIGH, expected LOW
KLV-G10 | tricky | category: ok | priority: ok
Saved in evals/triage_v1.json
```

La comparación de dos versiones:

```text
$ uv run compare.py triage_v1 triage_v2
| | triage_v1 | triage_v2 |
| --- | --- | --- |
| Valid | 10/10 | 10/10 |
| Category | 9/10 | 9/10 |
| Priority | 9/10 | 10/10 |
| Total cost | $0.001986 | $0.002191 |
| Median latency | 0.30 s | 0.31 s |

Fixed: KLV-G09
Broken: none
```

Y el resumen, que aparece poco a poco:

```text
$ uv run summary.py
=== Summary for Raquel ===
There are 8 tickets, and 2 of them need an answer today: a pair of glasses that
went to another person, and a customer who can't log in to cancel an order.
The other 6 can wait.

First piece: 0.41 s | Complete: 0.96 s
```

**Tus números serán distintos.** No se evalúa que tengas una puntuación alta, sino que la hayas medido bien y hayas decidido con ella.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio Triaje de tickets de soporte, en tu ordenador o en Codespaces. Si no terminaste la versión estructurada, crea un repositorio con la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de su [solución de referencia](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-structured/.learn/solution).

2. Actualiza `main` y crea la rama de este proyecto:

   ```bash
   git switch main
   git pull
   git switch -c feature/measured-triage
   ```

3. Instala las librerías:

   ```bash
   uv add openai python-dotenv pydantic
   uv add --dev pytest pytest-asyncio ruff pyright
   ```

4. Descarga los 10 casos. Si el comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-evals) y descarga el archivo desde ahí:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl --create-dirs -o data/golden_set.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-evals/data/golden_set.json
   ```

   En PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/golden_set.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-evals/data/golden_set.json
   ```

5. Revisa tu `.env`. Usa **el mismo modelo para las dos versiones**: si cambias a la vez el prompt y el modelo, no sabrás cuál de los dos marcó la diferencia. Puedes ver los modelos disponibles hoy en tu perfil de 4Geeks, en **Recursos → LLM API Keys → View details**.

6. Añade esto al final de `pyproject.toml`. Así, `uv run pytest` ejecuta solo los tests que no llaman al modelo, y `uv run pytest -m live`, solo los que sí:

   ```toml
   [tool.pytest.ini_options]
   pythonpath = ["."]
   addopts = "-m 'not live'"
   markers = ["live: calls the real model"]
   asyncio_default_fixture_loop_scope = "function"
   ```

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Su trabajo |
| ------- | ---------- |
| `data/golden_set.json` | Los 10 casos. **No lo cambies** |
| `checks.py` | Comparar una respuesta con la esperada. No llama al modelo |
| `evaluate.py` | Ejecutar los 10 casos con una versión del prompt y guardar las puntuaciones |
| `compare.py` | Mostrar dos versiones una junto a la otra. No llama al modelo |
| `prompts/triage_v2.md` | Tu versión nueva |
| `summary.py` | El resumen, en streaming |
| `evals/` | Las puntuaciones de cada versión y tu informe, `REPORT.md` |
| `tests/` | Los tests de todo esto |

Trabaja por etapas. Cada una te deja con un programa que funciona, así que pruébalo antes de continuar.

### Etapa 1: Las comprobaciones

- [ ] En `checks.py`, escribe una función que reciba un caso y su `TriageResult`, y diga si la respuesta es **válida**, si la **categoría** es correcta, si la **prioridad** es correcta y si los textos son **privados**, sin ningún correo
- [ ] Un ticket que termina como `needs_review` lo tiene todo mal. No lo dejes fuera: parecería que tu programa funciona mejor
- [ ] Escribe sus tests con respuestas preparadas, sin llamar al modelo: una correcta, una por cada cosa que puede fallar y una sin triaje
- [ ] Escribe un test que compruebe que hay 10 casos distintos y que ninguno de sus textos está dentro de un archivo de `prompts/`

**Resultado esperado:** `uv run pytest` pasa en pocos segundos, incluso sin Internet.

### Etapa 2: El punto de partida

- [ ] En `evaluate.py`, ejecuta los 10 casos con la versión que escribas en el comando, `uv run evaluate.py triage_v1`. Usa tu `triage_batch`: debes evaluar el mismo código que usa Raquel
- [ ] Muestra la respuesta esperada junto a cada fallo
- [ ] Guarda la puntuación, el coste y los segundos de cada caso en `evals/triage_v1.json`

**Resultado esperado:** la evaluación que aparece en el reto, con tus resultados. Esta es tu línea base, el número que tienes que mejorar.

### Etapa 3: ¿Por qué falla?

- [ ] En `evals/REPORT.md`, escribe una tabla con cada fallo: su ID, qué respondió, qué esperabas y una **etiqueta**

  | Etiqueta | Qué ocurre |
  | -------- | ---------- |
  | `hallucination` | Se inventa algo que no está en el ticket |
  | `truncation` | La respuesta se corta antes de terminar |
  | `refusal` | Se niega a responder algo razonable |
  | `format drift` | No respeta el formato que pediste |
  | `stale knowledge` | Usa algo que ya no es verdad |
  | `reasoning error` | Entendió el ticket y aplicó mal las reglas |

- [ ] Escribe en una frase qué tienen en común los fallos

**Resultado esperado:** sabes qué quieres arreglar **antes** de tocar el prompt.

### Etapa 4: Un cambio

- [ ] Copia `triage_v1.md` como `triage_v2.md` y cambia **una sola cosa**. Escribe en el informe qué esperas que ocurra
- [ ] No copies un ticket del golden set en el prompt. Sería como repartir el examen con las respuestas
- [ ] Evalúa `triage_v2`

**Resultado esperado:** hay dos archivos en `evals/` y `triage_v1.md` no ha cambiado.

### Etapa 5: Comparar y decidir

- [ ] En `compare.py`, lee los dos archivos guardados y muestra la tabla, los casos que se **arreglaron** y los que se **estropearon**
- [ ] Copia la tabla en `REPORT.md` y escribe tu decisión en 3 a 5 frases: qué versión usarías, qué números la apoyan y qué probarías después

**Resultado esperado:** la comparación que aparece en el reto. Puedes repetirla las veces que quieras, porque no hace ninguna llamada.

### Etapa 6: El resumen, mientras se escribe

- [ ] En `summary.py`, lee `output/triage.json` y pide al modelo un resumen en texto normal, con su propio prompt, `prompts/summary_v1.md`. Envíale los triajes, no los textos de los tickets
- [ ] Muestra cada trozo en cuanto llegue. Así se lee una respuesta en streaming:

  ```python
  stream = await client.chat.completions.create(model=model, messages=messages, stream=True)
  async for chunk in stream:
      if chunk.choices and chunk.choices[0].delta.content:
          print(chunk.choices[0].delta.content, end="", flush=True)
  ```

- [ ] Muestra cuánto tardó el primer trozo y cuánto la respuesta completa

**Resultado esperado:** el texto aparece poco a poco, y el primer tiempo es menor que el segundo.

### Comprueba tu trabajo

- [ ] Apaga Internet o escribe una clave equivocada: `uv run pytest` sigue pasando
- [ ] En un test, cambia la prioridad esperada de un caso. El test falla. Después deshaz el cambio
- [ ] `uv run ruff check` y `uv run pyright` terminan sin errores

⚠️ **IMPORTANTE:** No cambies las respuestas esperadas para que suba la puntuación. Si no estás de acuerdo con una, explícalo en tu informe: es una conversación muy buena para tener con Raquel.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: ¿`triage_v1` acierta 10 de 10? Entonces busca el mismo resultado por menos dinero: quita algo del prompt y comprueba si los sigue acertando.
>
> Nota: Con 10 casos, uno más o uno menos puede ser casualidad. Si la diferencia es así de pequeña, dilo en tu decisión.
>
> Nota: Cada evaluación hace entre 10 y 30 llamadas. Necesitas dos. Si algo falla en `compare.py`, no tienes que evaluar otra vez.

---

## ✅ Qué vamos a evaluar

- [ ] `uv run pytest` pasa sin llamar al modelo y cubre las comprobaciones y el golden set
- [ ] `evals/` tiene las puntuaciones de las dos versiones, con los mismos 10 casos y el mismo modelo
- [ ] Entre `triage_v1.md` y `triage_v2.md` hay un solo cambio, y ningún ticket del golden set
- [ ] `REPORT.md` tiene una etiqueta para cada fallo, la tabla de las dos versiones y una decisión que usa sus números
- [ ] El resumen se muestra en streaming, con el tiempo hasta el primer trozo y el tiempo total
- [ ] La clave y `.env` no están en el repositorio

> Nota: Quedarse con `triage_v1` es una decisión correcta si los números la apoyan.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `feature/measured-triage` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La tabla de la comparación y tu decisión
   - El cambio que hiciste en el prompt, en una frase
   - Los dos tiempos de tu resumen
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos. Comprueba también que `.env` no está en la lista de archivos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
