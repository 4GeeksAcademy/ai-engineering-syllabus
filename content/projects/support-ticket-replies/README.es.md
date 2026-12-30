# De la petición a una función probada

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

> 📌 Este proyecto continúa **Triaje de tickets listo para agentes**. Trabajarás en el mismo repositorio, en una rama nueva.

Esta mañana llegó este mensaje de Raquel:

> "El triaje funciona muy bien. Ahora lo que nos quita tiempo es **escribir las respuestas**. Recibimos unos 60 tickets al día, y cada una nos lleva unos 5 minutos.
>
> ¿Podría escribirlas el programa? En el idioma del cliente, si puede. Alguien de mi equipo las leerá antes de enviarlas, o al menos las difíciles. Tiene que ser rápido y sonar como nosotros, no como un robot.
>
> Ah, y no puede prometer cosas. El mes pasado alguien prometió un reembolso que no podíamos dar, y fue un desastre. Si comprobar eso es complicado, dejadlo para la semana que viene, ¡pero que no se olvide!
>
> ¿Puedo ver algo el viernes?"

Podrías copiar el mensaje al agente, y en diez minutos tendrías un programa. También tendría respuestas que nadie dio: ¿qué es "rápido"? ¿Cuáles son los tickets difíciles? ¿Y si el ticket no trae el número de pedido?

En este proyecto, **el agente escribe el código, y tú escribes qué significa "está terminado"** antes de que empiece.

### Lo que verá Raquel

```text
$ uv run replies.py
=== Reply drafts. Nothing has been sent ===
Prompt: reply_v1 | Model: your-model

KLV-B01 | HIGH | draft in English
  We're sorry. You received the order of another person, and we understand that you need your glasses.

  We're going to look for your order today. Please send us your order number and a photo of the label.

  The Kelvia support team
  Missing: Order number, Photo of the label
...
KLV-B07 | LOW | needs a person: The answer of the model wasn't valid
...
Drafts to review: 7 of 8
Total cost: $0.002086

Saved in output/drafts.json
```

Y lo que verá otra persona del equipo en tu historial, de abajo arriba:

```text
docs: add the review of the first drafts
feat: write a reply draft for each ticket
test: add the acceptance tests of the reply drafts
docs: add the spec of the reply drafts
docs: add the note about the reply drafts
```

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio Support Ticket Triage, en tu ordenador o en Codespaces. Si no terminaste el proyecto anterior, crea un repositorio desde la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de la solución de la [versión con mediciones](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-evals/.learn/solution) y, después, los de la [versión lista para agentes](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/agent-ready-triage/.learn/solution).

2. Actualiza `main` y crea la rama de este proyecto:

   ```bash
   git switch main
   git pull
   git switch -c feature/reply-drafts
   ```

3. Comprueba que partes de algo que funciona:

   ```bash
   uv run pytest
   uv run ruff check
   uv run pyright
   ```

   Cada comando termina con una línea como estas. Si escribiste tus propios tests, tu número puede ser distinto de 29, pero no puede fallar ninguno:

   ```text
   29 passed, 1 deselected
   All checks passed!
   0 errors, 0 warnings, 0 informations
   ```

4. Crea la carpeta de tus documentos, `docs/reply-drafts/`, y la de tus tests, `tests/acceptance/`.

Los tests no llaman al modelo. `uv run replies.py` hace una llamada por ticket, 8 en total, y la necesitarás una o dos veces. El agente gasta el mismo presupuesto mensual: empieza un chat nuevo en cada etapa. Puedes ver los modelos disponibles en tu perfil de 4Geeks, en **Recursos → LLM API Keys → View details**.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Qué responde |
| ------- | ------------ |
| `docs/reply-drafts/note.md` | ¿Vale la pena? |
| `docs/reply-drafts/spec.md` | ¿Qué tiene que hacer y cómo lo comprobaremos? |
| `docs/reply-drafts/plan.md` | ¿Cómo lo construiremos? |
| `docs/reply-drafts/tasks.md` | ¿En qué orden y qué falta? |
| `tests/acceptance/` | ¿Está terminado? |
| `replies.py` y `prompts/reply_v1.md` | El código, que escribe el agente |
| `docs/reply-drafts/review.md` | ¿Sirven los borradores? |

### Etapa 1: ¿Vale la pena?

- [ ] Lee otra vez el mensaje y escribe las preguntas que le harías a Raquel. Busca al menos 5 cosas que dos personas podrían entender de forma distinta
- [ ] Cuando tengas tu lista, y no antes, lee [las respuestas de Raquel](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-ticket-replies/raquel-answers.es.md)
- [ ] Escribe `note.md`, de una página como máximo, con:
  - El **usuario** y qué hace **hoy**, con su tiempo
  - La **métrica** que dirá si funciona
  - El **ahorro** que estimas, menos lo que cuesta el modelo. De momento, usa el coste de una llamada de tu log, `logs/triage.jsonl`
  - Qué **queda fuera**
  - El **riesgo principal**
- [ ] Commit: `docs: add the note about the reply drafts`

**Resultado esperado:** una nota que Raquel puede leer en dos minutos y responder "sí" o "no".

> Nota: Cuidado con el ahorro. Si una persona sigue leyendo cada borrador, no ahorras los 5 minutos. ¿Y qué pasa con los borradores que no sirven?

### Etapa 2: ¿Qué tiene que hacer?

- [ ] En `spec.md`, escribe entre 8 y 12 requisitos en EARS, cada uno con su ID y **cómo se comprueba**: con un test o con una persona
- [ ] Incluye lo que puede ir mal: el ticket no tiene un triaje válido, la respuesta no es válida, el modelo no responde
- [ ] Escribe las decisiones que no estaban en el mensaje y lo que queda fuera
- [ ] Incluye el requisito de los reembolsos: si un borrador promete uno, tiene que mirarlo una persona. **Márcalo como pendiente**, con la palabra `pending`
- [ ] En `plan.md`, escribe qué archivos crearás, cuáles no cambian y las firmas de las funciones
- [ ] En `tasks.md`, escribe tareas pequeñas. Cada una cita sus requisitos y dice cómo se comprueba. La de los reembolsos está ahí, sin hacer
- [ ] Pregunta al agente en un chat nuevo: `Lee docs/reply-drafts/. Vas a construirlo. ¿Qué tendrías que preguntarme? No escribas código.` Mejora la spec con sus preguntas
- [ ] Commit: `docs: add the spec of the reply drafts`

**Resultado esperado:** al agente no le queda ninguna pregunta importante.

⚠️ **IMPORTANTE:** Dos decisiones son fijas. Hay **una sola llamada** al modelo por ticket, validada con Pydantic. Y el programa **no puede enviar nada**: solo guarda `output/drafts.json`.

### Etapa 3: Los tests, en rojo

- [ ] Crea `replies.py` solo con las firmas de tu plan. Cada función tiene una línea: `raise NotImplementedError`. Añade a `models.py` los modelos que necesites
- [ ] Pide al agente un test para cada requisito que se comprueba con un test. El nombre dice cuál, como `test_r4_...`. No llaman al modelo: sustituye `ask` por una respuesta preparada, como hiciste en otros tests
- [ ] Lee cada test y responde: **si el programa lo hiciera mal, ¿este test lo encontraría?** Si no, cámbialo
- [ ] Ejecuta `uv run pytest`. Los nuevos fallan con `NotImplementedError`, y los 29 de antes pasan
- [ ] Añade una regla a `AGENTS.md`: el agente no cambia `tests/acceptance/`. Si un test parece equivocado, se detiene y explica por qué
- [ ] Commit: `test: add the acceptance tests of the reply drafts`

**Resultado esperado:** tests en rojo por el motivo correcto. Si fallan con `ImportError`, todavía no dicen nada de tu programa.

### Etapa 4: El agente escribe

- [ ] En un chat nuevo, pídele que haga tus tareas **una a una** y que se detenga después de cada una
- [ ] Después de cada tarea, lee el cambio con `git diff` y ejecuta sus tests. Compáralo con la spec, no con lo que imaginabas
- [ ] Si algo no está bien, pregúntate primero si la spec lo decía. Si no lo decía, cambia la spec antes que el código
- [ ] Cuando termines, `uv run pytest`, `uv run ruff check` y `uv run pyright` pasan
- [ ] Commit: `feat: write a reply draft for each ticket`. Si lo prefieres, haz un commit por tarea

**Resultado esperado:** todos los tests están en verde, y este comando, con el ID de tu commit de la etapa 3, no muestra nada:

```bash
git diff <commit-of-the-tests> -- tests/acceptance
```

> Nota: ¿De verdad hay un test equivocado? Cámbialo **tú**, en un commit aparte que explique por qué. Es normal, y es muy distinto de que el agente lo haga en silencio.

### Etapa 5: ¿Sirven los borradores?

Los tests en verde dicen que el programa hace lo que escribiste. No dicen si los textos son buenos.

- [ ] Escribe tu clave real en `.env` y ejecuta `uv run main.py` y `uv run replies.py`. El primero muestra el triaje de los 8 tickets, y el segundo, cuántos borradores hay que revisar y el coste. Cuando termines, vuelve a poner la falsa
- [ ] En `review.md`, escribe para cada uno de los 8 tickets si enviarías el borrador **tal como está**, **con cambios** o **no**, y por qué. Comprueba también el idioma
- [ ] Compara el resultado con la métrica de tu nota y actualiza el coste con el real
- [ ] Escribe una cosa que encontró la revisión y que ningún test podía encontrar
- [ ] Actualiza `memory-bank/status.md` y `memory-bank/plan.md`. La comprobación de los reembolsos es la siguiente tarea
- [ ] Commit: `docs: add the review of the first drafts`

**Resultado esperado:** puedes decirle a Raquel, con un número, si los borradores están listos para que los use su equipo.

### Comprueba tu trabajo

- [ ] Cada requisito de `spec.md` tiene un test, una persona que lo comprueba o la palabra `pending`
- [ ] En `git log --oneline`, la spec va antes que los tests, y los tests antes que el código
- [ ] Apaga Internet: `uv run pytest` sigue pasando
- [ ] En `logs/triage.jsonl` no hay ningún texto de un ticket ni de un borrador

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él.

> Nota: En clase probablemente terminarás tu lista de preguntas y empezarás la nota.
>
> Nota: ¿Un borrador promete un reembolso? No lo arregles ahora. Escríbelo en tu revisión: es el mejor motivo para hacer la siguiente tarea.

---

## ✅ Qué vamos a evaluar

- [ ] `note.md` tiene el usuario, la métrica, la situación de hoy, el ahorro menos el coste, lo que queda fuera y el riesgo principal
- [ ] `spec.md` resuelve las ambigüedades del mensaje, y cada requisito dice cómo se comprueba
- [ ] `tasks.md` cita los requisitos, y la tarea de los reembolsos está pendiente
- [ ] El historial muestra la spec, los tests en rojo y el código, en ese orden
- [ ] `uv run pytest` pasa sin llamar al modelo, con los 29 tests de antes, y el agente no ha cambiado los tests de aceptación
- [ ] Hay una llamada por ticket, validada con Pydantic, y un fallo en uno no detiene los demás
- [ ] `review.md` tiene una decisión para cada borrador y compara el resultado con la métrica
- [ ] La clave y `.env` no están en el repositorio

> Nota: No se evaluará lo buenos que son los borradores, sino que sepas cómo de buenos son.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `feature/reply-drafts` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La ambigüedad del mensaje que habría causado el mayor problema, y cómo la resolviste
   - El resultado de `uv run pytest`, `uv run ruff check` y `uv run pyright`
   - Cuántos de los 8 borradores enviarías, y qué no encontró ningún test
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos. Comprueba también que `.env` no está en la lista de archivos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une el Pull Request a `main`. Harás la tarea pendiente en otro proyecto, que empieza ahí.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
