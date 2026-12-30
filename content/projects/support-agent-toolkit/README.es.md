# El kit de tu equipo para trabajar con agentes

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

> 📌 Este proyecto continúa **De la petición a una función probada**. Trabajarás en el mismo repositorio, en una rama nueva.

La semana pasada le explicaste lo mismo al agente cuatro veces: qué tres comandos tiene que ejecutar antes de terminar. También le explicaste cómo escribir una spec, dos veces, y la segunda salió peor porque tenías prisa.

Y esta mañana, Raquel trajo un ticket que era urgente y que el programa había puesto en LOW. Debería entrar en el golden set, para que no vuelva a pasar. ¿Quién recuerda cómo se hace, sin copiar el teléfono del cliente?

Lo que explicas dos veces debería estar en el repositorio. En este proyecto prepararás un pequeño **kit de herramientas**, para que cualquier persona del equipo, con su propio editor, tenga la misma forma de trabajar:

| Herramienta | De dónde sale | Quién la empieza |
| ----------- | ------------- | ---------------- |
| `/check` | La escribes tú | Siempre una persona, con su nombre |
| Una skill pública | La escribió otra persona. **La revisas antes de instalarla** | El agente, cuando encaja |
| `write-spec` | La escribes tú, a partir de la spec que ya tienes | El agente, cuando encaja |
| `add-golden-case` | La escribes tú | El agente, cuando encaja |

### Lo que verá tu equipo

Llega el ticket de Raquel y el agente ya sabe cómo se hace. También sabe qué **no** puede decidir:

```text
Tú:      Este ticket era urgente y el programa lo puso en LOW. No quiero que vuelva a pasar.
         "Hello! Lovely shop, everything arrived really fast :) ..."

Agente:  Voy a usar add-golden-case. He quitado el nombre y el teléfono.
         Necesito que una persona me diga:
         1. La categoría correcta: DELIVERY, RETURN, BILLING, TECHNICAL o COMPLAINT
         2. La prioridad correcta: LOW, MEDIUM o HIGH
         3. Quién lo decidió y cuándo
         No puedo elegirlas yo: sería medir al modelo con su propia opinión.
```

Es un ejemplo: tu agente usará otras palabras.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio Support Ticket Triage, en tu ordenador o en Codespaces. Si no terminaste el proyecto anterior, crea un repositorio desde la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de [su solución](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-replies/.learn/solution), que tiene todos los anteriores. Su `README.md` dice qué librerías necesitas.

2. Actualiza `main` y crea la rama de este proyecto:

   ```bash
   git switch main
   git pull
   git switch -c feature/agent-toolkit
   ```

3. Comprueba que partes de algo que funciona:

   ```bash
   uv run pytest
   uv run ruff check
   uv run pyright
   ```

   Cada comando termina con una línea como estas. Si escribiste tus propios tests, tu número puede ser distinto de 42, pero no puede fallar ninguno:

   ```text
   42 passed, 1 deselected
   All checks passed!
   0 errors, 0 warnings, 0 informations
   ```

4. Comprueba que tienes Node.js, porque lo necesita el programa que instala skills públicas:

   ```bash
   node --version
   ```

   Verás un número de versión, como `v24.1.0`.

   Si no se encuentra el comando en Codespaces, ejecuta `nvm install --lts` y abre una terminal nueva. En tu ordenador, instálalo desde [nodejs.org](https://nodejs.org).

5. Comprueba que `.env` tiene la clave falsa. Solo necesitarás la real en la etapa 4.

El agente gasta el presupuesto mensual de tu clave: abre un chat nuevo en cada etapa. El proyecto necesita **22 llamadas** en la etapa 4 y 10 chats muy cortos en la etapa 5. Puedes ver los modelos disponibles en tu perfil de 4Geeks, en **Resources → LLM API Keys → View details**.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de codificación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué tienes que hacer

| Archivo | Su función |
| ------- | ---------- |
| `.agents/skills/<name>/SKILL.md` | Una carpeta por skill. Copilot en VS Code y Cursor (ahora se llama Grok Build) las leen aquí |
| `docs/toolkit/public-skill.md` | Lo que leíste antes de instalar algo de otra persona |
| `docs/drafts-export/spec.md` | La primera spec que escribe tu skill |
| `data/golden_cases.md` | De dónde sale cada caso nuevo y quién decidió su respuesta |
| `docs/toolkit/activation.md` | Cuándo se activan las skills y cuándo no |

Usarás la misma lista en todas las skills: **un solo objetivo, entradas declaradas, resultado con estructura, criterios de aceptación y qué hacer cuando algo sale mal**.

### Etapa 1: El comando `/check`

- [ ] Crea `.agents/skills/check/SKILL.md`. La última línea de su cabecera es la que la convierte en un comando: el agente no puede empezarla solo

  ```text
  ---
  name: check
  description: ...
  disable-model-invocation: true
  ---
  ```

- [ ] Escribe sus pasos: ejecutar ruff, pyright y pytest, **los tres aunque uno falle**, y responder con una tabla corta. No arregla nada
- [ ] En un chat nuevo, escribe `/check`. Después abre otro y pregunta `¿El proyecto está sano?`: no debería activarse
- [ ] Rompe algo a propósito, como un `import` que no se usa, y ejecuta `/check` otra vez. Al terminar, déjalo como estaba
- [ ] Commit: `chore: add the check command`

**Resultado esperado:** la tabla dice la verdad en los dos casos, y el agente no ha corregido tu error.

> Nota: ¿No aparece `/check`? El `name` tiene que ser igual que la carpeta. Si todo está bien, abre un chat nuevo o reinicia el editor.

### Etapa 2: Una skill de otra persona

Una skill es texto, pero tu agente la obedecerá con tus permisos: tus archivos, tu terminal y tu conexión a Internet. Revísala como el código de alguien que no conoces.

- [ ] Elige algo que tu repositorio necesite y búscalo. Por ejemplo: commits, documentación o tests

  En Git Bash, macOS, Linux o Codespaces:

  ```bash
  npx skills@1.13.1 find commit
  ```

  En PowerShell:

  ```powershell
  npx.cmd skills@1.13.1 find commit
  ```

  Verás una lista de skills. Cada una tiene su propietario, su nombre, su número de instalaciones y un enlace. Si antes pregunta `Ok to proceed?`, escribe `y`.

- [ ] Abre **2 o 3 candidatas** en GitHub y lee cada `SKILL.md` completo, con sus scripts si los tiene. No instales nada todavía
- [ ] En `docs/toolkit/public-skill.md`, responde para cada una:

  1. ¿Qué hace, en una frase?
  2. ¿Qué comandos ejecuta y qué archivos cambia?
  3. ¿Usa Internet o pide una clave?
  4. ¿Necesita algo que no tienes?
  5. ¿Contradice tu `AGENTS.md`?
  6. ¿La aceptas? ¿Por qué y con qué condición?

- [ ] Instala solo la que aceptes. Cambia el propietario, el repositorio y el nombre:

  En Git Bash, macOS, Linux o Codespaces:

  ```bash
  npx skills@1.13.1 add <owner>/<repository> --skill <name> --agent github-copilot cursor
  ```

  En PowerShell:

  ```powershell
  npx.cmd skills@1.13.1 add <owner>/<repository> --skill <name> --agent github-copilot cursor
  ```

- [ ] Lee con `git diff` o `git status` lo que ha creado: la carpeta de la skill y `skills-lock.json`, que dice de dónde viene
- [ ] Úsala una vez en una tarea real
- [ ] Commit: `chore: install a reviewed public skill`

**Resultado esperado:** al menos una candidata rechazada, con un motivo que sale de su texto.

Este es un ejemplo de rechazo, y es una skill real con miles de instalaciones:

> **`pytest-coverage`**, de `github/awesome-copilot`. Ejecuta `pytest --cov` y añade tests hasta cubrir todas las líneas. **Rechazada:** necesita `pytest-cov`, que no tenemos, y su objetivo es un número. Un test puede ejecutar una línea sin comprobar nada, y queremos tests que encuentren errores.

> Nota: El número de instalaciones dice que es popular, no que sea buena para ti. Y `npx skills` envía datos de uso anónimos. Si no quieres, escribe `DISABLE_TELEMETRY=1` antes del comando. En PowerShell, ejecuta primero `$env:DISABLE_TELEMETRY=1`.

### Etapa 3: `write-spec`

- [ ] Mira cómo escribiste `docs/reply-drafts/spec.md`: ¿qué necesitabas saber, qué preguntaste y en qué orden trabajaste? Eso es tu skill
- [ ] Escribe `.agents/skills/write-spec/SKILL.md` con los cinco puntos de la lista. Tiene que **detenerse después de sus preguntas** y esperar las respuestas. Usa tu spec como formato
- [ ] En un chat nuevo, copia el [mensaje 1 de Raquel](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-agent-toolkit/raquel-messages.es.md) y pide su spec. No digas el nombre de la skill
- [ ] Cuando haya hecho sus preguntas, y no antes, lee [la parte 1 de sus respuestas](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-agent-toolkit/raquel-answers.es.md) y respóndele
- [ ] Comprueba `docs/drafts-export/spec.md` con los criterios de aceptación de tu propia skill. Si algo está mal, corrige **la skill**, borra el archivo y repite
- [ ] Haz dos commits: `feat: add the write-spec skill` y `docs: add the spec of the drafts export`

**Resultado esperado:** una spec que tú habrías firmado, con todos sus requisitos pendientes. En este proyecto no se construye nada de ella.

> Nota: Raquel quiere un orden de las filas que no es el de R7. ¿Lo vio tu skill?

### Etapa 4: `add-golden-case`

- [ ] Escribe `.agents/skills/add-golden-case/SKILL.md`. Tiene que cumplir estas cuatro condiciones:
  - El caso sale de un **fallo real**: alguien puede decir qué respondió el programa
  - Quita los datos personales y no cambia nada más
  - **Pregunta a una persona** la categoría y la prioridad correctas. No las propone
  - Guarda el caso en `data/golden_set.json` y, en `data/golden_cases.md`, de dónde sale
- [ ] Commit: `feat: add the add-golden-case skill`
- [ ] Tu test pide exactamente 10 casos. Cámbialo **tú**: los diez primeros tienen que seguir ahí, sin casos repetidos y con al menos 4 normales, 3 límite y 3 con trampa. Commit: `test: let the golden set grow`
- [ ] En un chat nuevo, copia el mensaje 2 de Raquel. Cuando la skill pregunte, lee la parte 2 de sus respuestas
- [ ] Lee el cambio con `git diff`. ¿Los diez casos de antes son iguales? ¿Hay algún nombre o teléfono?
- [ ] Commit: `test: add a golden case from a real failure`

Las notas de `evals/` se hicieron con 10 casos. Si evalúas solo una versión con 11, `compare.py` no se da cuenta y puede decir esto:

```text
| Priority | 9/10 | 11/10 |
```

- [ ] Escribe tu clave real en `.env`, evalúa otra vez **las dos** versiones con `uv run evaluate.py triage_v1` y `uv run evaluate.py triage_v2`, y vuelve a poner la falsa
- [ ] Añade la comparación nueva a `evals/REPORT.md` y di si cambia tu decisión
- [ ] Commit: `docs: evaluate both prompts with the new case`

**Resultado esperado:** un caso nuevo del que cualquiera se puede fiar, porque dice quién decidió su respuesta.

> Nota: ¿Tu versión del prompt acierta el caso nuevo? Perfecto: ahora sabrás si un cambio futuro lo estropea.

### Etapa 5: ¿Se activan cuando deben?

Una buena skill que no se activa es un archivo que nadie lee. Y si se activa cuando no debe, es peor.

- [ ] Para cada una de tus dos skills, escribe **5 peticiones**: 3 que deben activarla y 2 que no. Usa las palabras de Raquel o de alguien de tu clase, sin el nombre de la skill. Las 2 tienen que ser peticiones **parecidas**: "¿qué hora es?" no demuestra nada
- [ ] Envía cada una en un chat nuevo y añade al final: `No cambies ningún archivo todavía. Primero dime qué vas a hacer.`
- [ ] Mira en el chat si abrió el `SKILL.md`. No se lo preguntes al agente: puede decir que la usó sin haberla abierto
- [ ] En `docs/toolkit/activation.md`, escribe qué esperabas y qué pasó
- [ ] Si una falla, cambia su **descripción**, repite esa petición y escribe qué cambiaste. Los pasos no importan aquí: el agente todavía no los ha leído
- [ ] Actualiza `memory-bank/status.md` y `memory-bank/plan.md`
- [ ] Commit: `docs: add the activation test`

**Resultado esperado:** una tabla de 10 peticiones con lo que pasó en cada una.

### Comprueba tu trabajo

- [ ] `/check` dice que todo está bien, y `uv run pytest` pasa sin Internet
- [ ] Cada skill tiene los cinco puntos de la lista
- [ ] `git diff main -- tests/acceptance` no muestra nada
- [ ] No hay ningún nombre, teléfono ni clave en los archivos que has añadido

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él.

> Nota: En clase probablemente terminarás `/check` y empezarás la revisión de las skills públicas.

---

## ✅ Qué vamos a evaluar

- [ ] `/check` ejecuta los tres comandos, informa sin arreglar, y solo una persona puede empezarlo
- [ ] `public-skill.md` responde a las seis preguntas para al menos 2 candidatas, rechaza al menos una, y los motivos salen de su texto
- [ ] La skill instalada está en el repositorio con `skills-lock.json`
- [ ] `write-spec` y `add-golden-case` tienen un solo objetivo, entradas declaradas, resultado con estructura, criterios de aceptación y qué hacer cuando algo sale mal
- [ ] `write-spec` pregunta antes de escribir, y `drafts-export/spec.md` tiene las respuestas de Raquel
- [ ] El caso nuevo sale del fallo real, no tiene datos personales, y `golden_cases.md` dice quién decidió su respuesta
- [ ] El test del golden set sigue protegiendo los diez primeros casos, y las dos versiones del prompt se evaluaron con 11
- [ ] `activation.md` tiene 3 peticiones que deben activar cada skill y 2 que no, con el resultado real

> Nota: No se evaluará que todas se activen a la primera. Un fallo con su corrección vale más que diez "sí".

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `feature/agent-toolkit` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La skill pública que rechazaste y la frase de su texto que te hizo decidir
   - El resultado de `/check`
   - Una petición que no hizo lo que esperabas y qué cambiaste
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos. Comprueba también que `.env` no está en la lista de archivos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une el Pull Request a `main`. Tu próximo proyecto empieza ahí.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
