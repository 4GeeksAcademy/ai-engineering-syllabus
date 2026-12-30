# Triaje con revisión obligatoria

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

> 📌 Este proyecto continúa **El kit de tu equipo para trabajar con agentes**. Trabajarás en el mismo repositorio, con dos Pull Requests.

El lunes, Raquel te escribió:

> "Los borradores están genial. Solo una cosa antes de que mi equipo los use a diario: el viernes, uno decía **'hoy te devolvemos el importe completo'**. Nadie lo había aprobado. Menos mal que Marta lo leyó antes de enviarlo. Un borrador que promete dinero no puede parecer un borrador normal."

Tu agente puede escribir ese cambio en dos minutos. La pregunta es otra: **¿quién dice que está bien?** El código llega rápido, está bien escrito y el agente siempre suena seguro. Si lo aceptas sin leerlo, quien prometió el reembolso eres tú.

En este proyecto el agente escribe, y nada llega a `main` sin tu revisión:

| Parte | Qué hace el agente | Qué te protege |
| ----- | ------------------ | -------------- |
| **1. Promesas de reembolso** | Una función nueva | Tu spec, un test que no puede cambiar y tus comentarios en el Pull Request |
| **2. Una función que hace demasiado** | Un refactor, sin cambiar el comportamiento | Una **suite fija**: tests que ya estaban antes y que nadie toca |

### Lo que verá tu equipo

El borrador del viernes ya no llega como un borrador. El equipo de Raquel ve esto:

```text
KLV-B06 | MEDIUM | needs a person: The draft promises a refund
```

Y en tu Pull Request, cualquiera puede leer por qué el código es así:

```text
Tú:      replies.py, línea 104
         El borrador se rechaza, pero el log dice "valid". Cuando Raquel pregunte
         cuántas promesas hemos parado esta semana, nadie podrá responder.
         Escribe un resultado distinto para este caso.

Agente:  Hecho. Ahora el log dice "refund_promise".
         Commit: fix: log the refused promises with their own result
```

Es un ejemplo: tu agente escribirá otro código, y tú encontrarás otras cosas.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio Support Ticket Triage, en tu ordenador o en Codespaces. Si no terminaste el proyecto anterior, crea un repositorio desde la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de [su solución](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-agent-toolkit/.learn/solution), que tiene todos los anteriores. Su `README.md` dice qué librerías necesitas.

2. Une el Pull Request del proyecto anterior si sigue abierto. Después actualiza `main` y crea la rama de la parte 1:

   ```bash
   git switch main
   git pull
   git switch -c feature/refund-promises
   ```

3. Comprueba que partes de algo que funciona:

   ```bash
   uv run ruff check
   uv run pyright
   uv run pytest
   ```

   Cada comando termina con una línea como estas. Si escribiste tus propios tests, tu número puede ser distinto de 45, pero no puede fallar ninguno:

   ```text
   All checks passed!
   0 errors, 0 warnings, 0 informations
   45 passed, 1 deselected
   ```

4. Comprueba que `.env` tiene la clave falsa. Los tests no llaman al modelo.

El agente gasta el presupuesto mensual de tu clave: abre un chat nuevo en cada etapa. El proyecto no necesita ninguna otra llamada. Si quieres ver borradores reales al final de la parte 1, son **8 llamadas**, y es opcional. Puedes ver los modelos disponibles en tu perfil de 4Geeks, en **Resources → LLM API Keys → View details**.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de codificación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué tienes que hacer

| Archivo | Su función |
| ------- | ---------- |
| `docs/reply-drafts/spec.md` | Dice qué es una promesa. Lo escribes tú antes de que empiece el agente |
| `tests/acceptance/test_refund_promises.py` | Demuestra R11. Te lo damos, y el agente no puede cambiarlo |
| `tests/fixed/test_triage_calls.py` | Demuestra que el triaje hace lo mismo que antes. Te lo damos, y nadie lo cambia |
| `docs/triage-refactor/goal.md` | Qué tiene que conseguir el refactor y cuándo está terminado |

### Parte 1: Un borrador que promete un reembolso

#### Etapa 1: Di qué es una promesa

En tu spec, R11 dice: "Si un borrador promete un reembolso, entonces el programa debe marcar el ticket como `needs_person`". Pero ¿qué es una promesa? Si no lo decides tú, lo decidirá el agente.

- [ ] Antes de seguir leyendo, decide cuáles de estas cuatro frases son promesas:

  1. "Entendemos que has pedido un reembolso."
  2. "Si nos envías una foto, te lo reembolsaremos."
  3. "Comprobaremos si te corresponde un reembolso."
  4. "We have already refunded you."

- [ ] Compáralo con la respuesta de Raquel: "Si el cliente va a pensar que le daremos dinero, o que ya se lo hemos dado, es una promesa. Si no lo tienes claro, que lo lea alguien de mi equipo: **leer uno de más cuesta un minuto, y una promesa que no es verdad cuesta dinero**"
- [ ] En `docs/reply-drafts/spec.md`, escribe otra vez R11 con esa definición. Añade ejemplos de promesas y de textos que solo mencionan un reembolso, **en inglés y en español**
- [ ] ¿Un vale es dinero? Raquel no lo ha dicho. Escríbelo como una pregunta que sigue abierta, y no lo decidas por ella
- [ ] Commit: `docs: say what a refund promise is`

**Resultado esperado:** alguien de tu clase lee tu R11 y clasifica las cuatro frases como tú.

> Nota: En esta versión, la 2 y la 4 son promesas. Una promesa con una condición sigue siendo una promesa.

#### Etapa 2: El agente trabaja en su rama

- [ ] Descarga el test de aceptación:

  En Git Bash, macOS, Linux o Codespaces:

  ```bash
  curl --create-dirs -o tests/acceptance/test_refund_promises.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_refund_promises.py
  ```

  En PowerShell:

  ```powershell
  curl.exe --create-dirs -o tests/acceptance/test_refund_promises.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_refund_promises.py
  ```

- [ ] Ejecútalo antes de cambiar nada: `uv run pytest tests/acceptance/test_refund_promises.py`. Los 7 tests con promesas fallan, y los otros 7 pasan. **Un test que nunca has visto fallar todavía no demuestra nada**
- [ ] Commit: `test: add the acceptance test of R11`
- [ ] En un chat nuevo, delega T7. Di qué spec y qué tarea tiene que leer, que la promesa se detecta **con código y no con otra llamada al modelo**, y que no puede cambiar `tests/acceptance/`
- [ ] Cuando termine, haz commit de su trabajo, sube la rama y abre un Pull Request hacia `main` en **tu** repositorio. No lo unas todavía

**Resultado esperado:** un Pull Request abierto, con los tests de R11 en verde.

> Nota: ¿Tu repositorio tiene otros nombres para sus funciones o sus archivos? El test usa `draft_batch` de `replies.py`. Si la tuya es distinta, lo más fácil es empezar desde la solución del proyecto anterior.

#### Etapa 3: Tu revisión

Los tests pasan. Tu revisión empieza aquí.

- [ ] Abre la pestaña **Files changed** de tu Pull Request y léela en este orden:

  1. **Los tests.** ¿Ha cambiado alguno, o ha desaparecido?
  2. **La lista de archivos.** ¿Hay algo que nadie pidió?
  3. **El código frente a la spec.** ¿Hace lo que dice R11, o solo lo que mira el test?

- [ ] Prueba al menos **3 frases que no estén en el test**, en los dos idiomas. ¿Encuentras una promesa que se cuele?
- [ ] Deja al menos **3 comentarios en líneas**, con el botón **+** que aparece junto a cada una. Cada comentario dice qué ves, qué consecuencia tiene y qué pides. Uno, como mínimo, pide una mejora
- [ ] Dale tus comentarios al agente y pide **un commit por cada comentario**. Lee cada cambio, súbelo y responde al comentario en GitHub con lo que se ha hecho

Compara estos dos comentarios:

| No ayuda | Ayuda |
| -------- | ----- |
| "Esto está mal, revísalo" | "'Revisaremos el pago y te devolveremos el dinero si...' pasa como borrador. La spec dice que una promesa con una condición cuenta. Añade este caso a los tests y corrígelo" |

**Resultado esperado:** 3 conversaciones que otra persona puede entender sin preguntarte.

> Nota: ¿El trabajo del agente es bueno a la primera? Es posible, y no tienes que inventarte errores. Escribe qué comprobaste y por qué lo aceptas, **con pruebas**, y pide al menos una mejora. GitHub no te deja aprobar tu propio Pull Request: la prueba de tu revisión son tus comentarios y los commits que los responden.

#### Etapa 4: Decide

- [ ] Ejecuta las tres comprobaciones y pega su resultado en el Pull Request
- [ ] Opcional, con tu clave real: si tienes `output/triage.json`, ejecuta `uv run replies.py` y lee los borradores. Son 8 llamadas. Después vuelve a poner la clave falsa
- [ ] Marca T7 como hecha, y actualiza `memory-bank/status.md` y `memory-bank/plan.md` si algo ha dejado de ser verdad
- [ ] Escribe una **nota de decisión** como último comentario, de 3 o 4 frases: ¿lo aceptas? ¿Qué pruebas tienes? ¿Qué aceptas sabiendo que no es perfecto?
- [ ] Une el Pull Request

**Resultado esperado:** la parte 1 está en `main`, y el motivo está escrito al lado.

### Parte 2: Una función que hace demasiado

Mira `triage_ticket`, en `triage.py`. Prepara los mensajes, llama al modelo, mide el tiempo, calcula el coste, escribe el log, valida la respuesta y decide si lo intenta otra vez. Funciona, pero cada cambio es un riesgo.

Vas a pedir un objetivo en lugar de unos pasos: el agente elige cómo, y una suite fija dice si está bien. Esta forma de trabajar solo tiene una trampa: **si el agente puede cambiar lo que lo mide, siempre puede ganar**.

#### Etapa 5: Primero, la suite

- [ ] Vuelve a `main`, actualízala y descarga la suite:

  En Git Bash, macOS, Linux o Codespaces:

  ```bash
  git switch main
  git pull
  curl --create-dirs -o tests/fixed/test_triage_calls.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_triage_calls.py
  uv run pytest tests/fixed
  ```

  En PowerShell:

  ```powershell
  git switch main
  git pull
  curl.exe --create-dirs -o tests/fixed/test_triage_calls.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_triage_calls.py
  uv run pytest tests/fixed
  ```

- [ ] Los 11 tests pasan con el código que tienes hoy. Lee sus nombres: son la lista de lo que no puede cambiar
- [ ] Comprueba que te protegen. Cambia `MAX_ATTEMPTS = 3` por `2` y ejecútalos. Deshazlo, borra la línea que escribe en el log que se agotó el tiempo (`timeout`) y ejecútalos otra vez. **Deja el código como estaba**
- [ ] En `AGENTS.md`, añade `tests/fixed/` a los archivos que el agente no puede cambiar
- [ ] Haz commit en `main`: `test: add the fixed suite of the triage`, y súbelo

**Resultado esperado:** la suite está en rojo con los dos errores y en verde sin ellos, y está en `main` **antes** de que exista el refactor.

> Nota: ¿Algún test falla con tu código de hoy? Mira primero la diferencia: tu programa puede tener otros nombres o escribir otros campos en el log. Si tu comportamiento es correcto, adapta la suite ahora, en su propio commit, y explica por qué. A partir de aquí, no cambia.

#### Etapa 6: Un objetivo, no unos pasos

- [ ] Crea la rama: `git switch -c refactor/triage-ticket`
- [ ] Escribe `docs/triage-refactor/goal.md`. Tiene que responder:

  1. ¿Cuál es el problema hoy y qué quieres?
  2. ¿Cuándo está terminado? Escribe criterios que se puedan comprobar con un comando o mirando el diff
  3. ¿Qué no puede tocar?
  4. ¿Cuándo se detiene y pregunta, si no lo consigue?

- [ ] Estos criterios tienen que estar:
  - `tests/fixed` pasa, y no hay cambios en `tests/`
  - `triage_ticket`, `triage_batch` y `read_answer` se usan igual que antes
  - `triage.py` es el único archivo de Python que cambia
  - `triage_ticket` solo decide si hay otro intento: no mide, no calcula el coste y no escribe el log
- [ ] Commit: `docs: add the goal of the triage refactor`
- [ ] En un chat nuevo, dale el objetivo al agente. Déjale trabajar hasta que termine o se detenga

**Resultado esperado:** la suite pasa, y no le has dicho al agente qué funciones tenía que crear.

> Nota: `replies.py` tiene código parecido, y es tentador corregir los dos. Hoy no: sus tests de aceptación sustituyen funciones **dentro de ese módulo**. Si se movieran, los tests fallarían aunque el programa funcionara, y no sabrías cuál de las dos cosas está mal.

#### Etapa 7: Revisa y entrega

- [ ] Haz commit del trabajo del agente. Después comprueba que nadie ha tocado la medida:

  ```bash
  git diff main --stat -- tests/
  ```

  No tiene que mostrar nada

- [ ] Sube la rama y abre el segundo Pull Request
- [ ] Revísalo como el primero, con al menos **2 comentarios en líneas** y los commits que los responden. La suite dice que hace lo mismo. **Tú** dices si es más fácil de leer
- [ ] Actualiza `memory-bank/status.md`, ejecuta las tres comprobaciones y escribe tu nota de decisión. Este no lo unas todavía

**Resultado esperado:** un Pull Request en el que solo cambian `triage.py` y documentos.

### Comprueba tu trabajo

- [ ] `uv run ruff check`, `uv run pyright` y `uv run pytest` pasan sin Internet
- [ ] El Pull Request de la parte 1 está unido, y el de la parte 2 está abierto
- [ ] Todos tus comentarios tienen respuesta, y puedes encontrar el commit de cada uno
- [ ] Puedes explicar cada función que ha escrito el agente, sin preguntarle

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él.

> Nota: En clase probablemente terminarás R11 y se lo delegarás al agente.

---

## ✅ Qué vamos a evaluar

- [ ] R11 dice qué es una promesa, con ejemplos en los dos idiomas, y se escribió antes que el código
- [ ] Un borrador que promete un reembolso termina como `needs_person` con su motivo, y uno que solo lo menciona sigue siendo un borrador
- [ ] La revisión de la parte 1 tiene al menos 3 comentarios en líneas, con una consecuencia y una petición, y commits que los responden
- [ ] Cada Pull Request tiene el resultado de las tres comprobaciones y una nota de decisión con pruebas
- [ ] La suite fija estaba en `main` antes que la rama del refactor, y `tests/` no cambia en la parte 2
- [ ] `goal.md` tiene criterios que se pueden comprobar, límites y cuándo detenerse
- [ ] `triage_ticket` solo decide si hay otro intento, y `triage.py` es el único archivo de Python que cambia en la parte 2

> Nota: No se evaluará cuántos errores encuentres. Una explicación clara de por qué aceptas algo vale tanto como un error.

---

## 📦 Cómo entregar

**Qué entregas:** la URL del Pull Request de la **parte 2**.

1. **Completa su descripción.** Incluye:
   - El enlace al Pull Request de la parte 1, ya unido
   - El resultado de `git diff main --stat -- tests/` y de las tres comprobaciones
   - El comentario de tus revisiones que crees que fue más útil, y por qué
2. **Comprueba que los dos son públicos.** Abre las dos URL en una ventana privada del navegador. Si ves tus cambios y tus comentarios, quien lo revise también podrá verlos. Comprueba también que `.env` no está en la lista de archivos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une el Pull Request a `main`.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
