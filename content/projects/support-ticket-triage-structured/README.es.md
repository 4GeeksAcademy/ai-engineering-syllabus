# Triaje estructurado de tickets con Pydantic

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

> 📌 Este proyecto continúa tu **Triaje de tickets de soporte**. Trabajarás en el mismo repositorio, en una rama nueva.

El equipo de Raquel lleva una semana usando tu programa. Les gusta tanto que quieren conectarlo al sistema de tickets. Y ahí empiezan los problemas: un programa no puede leer tres líneas de texto que a veces cambian de forma.

Un día la categoría llegó como `Delivery / Shipping`. Otro día la respuesta empezó con "Sure! Here's the triage". Para una persona es lo mismo. Para un programa es un error.

> "Necesito **datos**, no texto. Siempre los mismos cuatro campos: categoría, prioridad, un **resumen** y el siguiente paso.
>
> Si el modelo responde mal, **deja que se corrija**. Pero no insistas para siempre: después de tres intentos, marca el ticket como `needs_review` y alguien lo leerá.
>
> Mi equipo quiere mejorar las **instrucciones** del modelo sin tocar el código. Ponlas en su propio archivo.
>
> Y si las cambiamos, quiero saber **qué versión** decidió cada ticket.
>
> Aquí hay 8 tickets. No me hagas esperarlos uno a uno, pero **de tres en tres, como máximo**."

### Lo que verá Raquel

```text
=== Ticket Triage v2 ===
Prompt: triage_v1 | Model: your-model

KLV-B01 | DELIVERY | HIGH | Send the correct glasses with express delivery today.
KLV-B02 | RETURN | LOW | Explain the return period for unopened products.
KLV-B03 | BILLING | LOW | Send last month's invoice with the company tax number.
...
KLV-B08 | COMPLAINT | MEDIUM | Assign one person to read the history and call back.

Valid: 8 of 8
Attempts: 9
Total cost: $0.001863

Saved in output/triage.json. Details in logs/triage.jsonl
```

Este es un ticket en `output/triage.json`:

```json
{
  "ticket_id": "KLV-B02",
  "status": "valid",
  "triage": {
    "category": "RETURN",
    "priority": "LOW",
    "summary": "The customer asks how long they have to return a jacket.",
    "next_action": "Explain the return period for unopened products."
  },
  "attempts": 1,
  "cost": 0.000195,
  "seconds": 0.35
}
```

Y esta es una parte de `logs/triage.jsonl`. La primera respuesta no era válida y la segunda sí:

```json
{"time": "2026-12-28T17:17:47", "ticket_id": "KLV-B06", "prompt_version": "triage_v1", "model": "your-model", "attempt": 1, "input_tokens": 268, "output_tokens": 32, "cost": 0.000198, "seconds": 0.31, "result": "invalid"}
{"time": "2026-12-28T17:17:47", "ticket_id": "KLV-B06", "prompt_version": "triage_v1", "model": "your-model", "attempt": 2, "input_tokens": 394, "output_tokens": 33, "cost": 0.000263, "seconds": 0.31, "result": "valid"}
```

**Tus frases y tus números serán distintos.** Lo que no puede cambiar es la forma de los datos.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio Triaje de tickets de soporte, en tu ordenador o en Codespaces. Si no terminaste ese proyecto, crea un repositorio con la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de su [solución de referencia](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage/.learn/solution).

2. Actualiza `main` y crea la rama de este proyecto:

   ```bash
   git switch main
   git pull
   git switch -c feature/structured-triage
   ```

3. Instala Pydantic y las herramientas que revisan tu código:

   ```bash
   uv add openai python-dotenv pydantic
   uv add --dev ruff pyright
   ```

4. Descarga los tickets nuevos. Si el comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-structured) y descarga el archivo desde ahí:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl --create-dirs -o data/tickets_batch.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-structured/data/tickets_batch.json
   ```

   En PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/tickets_batch.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-structured/data/tickets_batch.json
   ```

5. Revisa tu `.env`. Es el mismo del proyecto anterior: tu clave, la URL, el modelo y sus precios. Si empiezas en otro ordenador o en un Codespace nuevo, créalo otra vez: no está en GitHub, y así debe ser. Los modelos que puedes usar están en tu perfil de 4Geeks, en **Recursos → LLM API Keys → View details**. Si el que usaste ya no aparece, elige otro. Lo explica la lección [Cómo obtener una API key de LLM en 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.es.md).

6. Añade esta línea a `.gitignore`. Los logs son de cada ordenador, no del repositorio:

   ```text
   logs/
   ```

7. Añade esto al final de `pyproject.toml`. Son las reglas que tu código debe cumplir:

   ```toml
   [tool.ruff.lint]
   select = ["E", "F", "I", "N", "D"]
   ignore = ["D100", "D104"]

   [tool.ruff.lint.per-file-ignores]
   "tests/*" = ["D"]

   [tool.ruff.lint.pydocstyle]
   convention = "google"
   ```

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Su trabajo |
| ------- | ---------- |
| `prompts/triage_v1.md` | Las instrucciones para el modelo. El número es su versión |
| `prompt_files.py` | Leer un prompt por su versión |
| `models.py` | Los modelos de Pydantic |
| `client.py` | Hablar con el modelo, ahora con `AsyncOpenAI` |
| `triage.py` | Validar las respuestas, reintentar y procesar el lote |
| `call_log.py` | Escribir una línea por cada llamada |
| `main.py` | Ejecutar el lote, mostrar el informe y guardar el resultado |

Trabaja por etapas. Cada una te deja con un programa que funciona, así que pruébalo antes de continuar.

### Etapa 1: El prompt sale del código

- [ ] Mueve `SYSTEM_PROMPT` a `prompts/triage_v1.md`. Ninguna instrucción para el modelo puede quedarse en un archivo `.py`
- [ ] En `prompt_files.py`, escribe `load_prompt("triage_v1")`. Retorna el texto y la versión

**Resultado esperado:** el programa hace lo mismo que antes. Alguien que no sabe Python ya puede leer y cambiar las instrucciones.

### Etapa 2: De texto a datos

- [ ] En `models.py`, crea `TicketTriage`:

  | Campo | Regla |
  | ----- | ----- |
  | `category` | Solo las cinco categorías de Kelvia |
  | `priority` | Solo `LOW`, `MEDIUM` o `HIGH` |
  | `summary` | Un texto de 1 a 200 caracteres |
  | `next_action` | Un texto de 1 a 200 caracteres |

- [ ] En el prompt, pide un objeto JSON con esos cuatro campos y sin ningún otro texto. Pide también que no incluya nombres, correos ni teléfonos
- [ ] En `triage.py`, escribe `read_answer(text)`. Retorna un `TicketTriage` o deja salir el `ValidationError`. Si el JSON tiene texto alrededor, quédate solo con la parte que va del primer `{` al último `}`

**Resultado esperado:** `read_answer` acepta un objeto JSON que viene después de "Sure!" y rechaza la categoría `Delivery`.

### Etapa 3: Otra oportunidad, con un tope

- [ ] Cuando una respuesta no sea válida, llama otra vez al modelo con la conversación completa: tus mensajes, su respuesta con el rol `assistant` y el error de Pydantic con el rol `user`
- [ ] El mensaje que le pide corregir la respuesta también es una instrucción: guárdalo en `prompts/retry_v1.md`
- [ ] Haz 3 intentos como máximo. Después, el ticket queda como `needs_review`, sin triaje, y el lote continúa
- [ ] Un timeout también cuenta como intento

**Resultado esperado:** ningún ticket detiene el programa y ninguno recibe más de 3 llamadas.

### Etapa 4: Qué pasó en cada llamada

- [ ] En `call_log.py`, añade una línea de JSON a `logs/triage.jsonl` por **cada llamada**, con los campos del ejemplo
- [ ] Un intento fallido también cuesta dinero: súmalo al coste del ticket
- [ ] El log no puede tener la clave ni el texto del ticket. Un cliente puede haber escrito ahí cualquier cosa

**Resultado esperado:** si un ticket necesitó dos intentos, tiene dos líneas.

### Etapa 5: De tres en tres

- [ ] Cambia `OpenAI` por `AsyncOpenAI`. Recibe los mismos parámetros y sus llamadas necesitan `await`
- [ ] Procesa los 8 tickets con `asyncio.gather` y un `asyncio.Semaphore(3)`
- [ ] Guarda los resultados en `output/triage.json`, en el orden de los tickets, y muestra el informe

**Resultado esperado:** la sesión completa que aparece en el reto.

### Etapa 6: Código limpio

- [ ] Corrige todo lo que encuentren `uv run ruff check` y `uv run pyright`

**Resultado esperado:** `All checks passed!` y `0 errors`.

### Comprueba tu trabajo

- [ ] **Fuerza un error:** en `models.py`, cambia `DELIVERY` por `SHIPPING`, sin tocar el prompt. En el log verás tickets con varios intentos. Algunos se corregirán y otros pueden acabar en `needs_review`. Después deshaz el cambio
- [ ] **Clave equivocada:** el programa sigue mostrando una línea y se detiene. Si algunas veces ves también un `RuntimeWarning`, no es un error tuyo: el programa se detuvo mientras empezaban otras llamadas
- [ ] Busca "You classify" en tus archivos `.py`. No debe aparecer

⚠️ **IMPORTANTE:** Valida las respuestas con Pydantic. Algunos servicios pueden obligar al modelo a respetar un formato, pero no lo permiten todos los modelos de tu lista. Así, tu programa funciona con cualquiera.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Un semáforo limita cuántas llamadas hay **a la vez**, no cuántas haces por minuto. Si ves el error del límite, espera un minuto o bájalo a 1.
>
> Nota: Una respuesta válida no siempre es correcta. `RETURN` puede ser una categoría válida y ser la equivocada. Eso lo medirás en el siguiente proyecto.
>
> Nota: Cada ejecución completa hace entre 8 y 24 llamadas. Mientras desarrollas, usa solo los dos primeros tickets.

---

## ✅ Qué vamos a evaluar

- [ ] Los 8 tickets terminan como `valid`. Uno que termina como `needs_review` no cuenta
- [ ] Todas las instrucciones para el modelo están en `prompts/`, sin secretos ni datos de clientes
- [ ] Una respuesta que no es válida recibe otro intento con su error, hasta 3 en total
- [ ] Cada línea del log tiene la versión del prompt, el modelo, el intento, los tokens y el coste
- [ ] Nunca hay más de 3 llamadas a la vez
- [ ] `uv run ruff check` y `uv run pyright` terminan sin errores
- [ ] La clave, los logs y `.env` no están en el repositorio

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `feature/structured-triage` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La salida completa de los 8 tickets
   - Dos líneas de tu log: una llamada válida y una que no lo fue. Si todas fueron válidas, usa las del error forzado
   - Una frase: ¿qué cambiarías primero en el prompt y por qué?
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos. Comprueba también que `.env` no está en la lista de archivos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une el Pull Request a `main`. El siguiente proyecto de esta serie empieza ahí.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
