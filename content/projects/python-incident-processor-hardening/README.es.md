# Refuerza el procesador de incidentes en Python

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

> 📌 Este proyecto continúa tu **Procesador de reportes de incidentes**. Trabajarás en el mismo repositorio, en una rama nueva.

Tu procesador de incidentes funcionó bien durante un mes. Hoy Raquel, que dirige el equipo de soporte de Kelvia, lo ejecutó con un archivo nuevo y se detuvo con veinte líneas de texto rojo. No hubo resumen y nadie sabía qué pasaba.

El archivo estaba dañado. La tienda que lo envió lo había abierto en otro programa y algunas filas se rompieron: columnas que faltan, comas que sobran, un carácter extraño. De cien tickets solo había cinco dañados, pero el programa los perdió todos.

> "Unas pocas filas malas no pueden dejarme sin informe. **Sáltalas, dime cuáles son y sigue.**
>
> Pero si el archivo no está, o falta una columna entera, no te inventes nada: **para y dime por qué** en una frase que yo entienda.
>
> También quiero un **log**, un registro de lo que pasa, para que el equipo técnico averigüe qué ocurrió sin preguntarme.
>
> Y otra cosa: me gustaría ver los **tickets abiertos de cada equipo**. El directorio de agentes sabe el equipo de cada uno. Si no responde, quiero mi informe igualmente.
>
> Recuerda la regla de los **emails**: no pueden aparecer en la pantalla, en los resultados ni en el log. Ni siquiera cuando la fila está rota."

### Lo que verá Raquel

Con el archivo dañado:

```text
=== Incident Report Processor ===
Records read: 101
Skipped: 6
- line 6, KLV-000005: missing_columns
- line 20, KLV-000019: too_many_columns
- line 35, KLV-000034: too_many_columns
- line 53, KLV-000052: invalid_encoding
- line 78, KLV-000077: missing_columns
- line 79, no ID: missing_columns
Valid: 91
Invalid: 4
- KLV-000012: invalid_agent_id
- KLV-000043: invalid_category
- KLV-000071: invalid_email
- KLV-000088: missing_score

Alerts: 1
- Average score 3.46 is below the minimum of 4.0

Open tickets by team:
- Billing: 4
- Deliveries: 6
- Returns: 2
- Technical: 9
- Unknown: 4

Files saved in output: summary.json, incidents_clean.json
Details in logs/processor.log
```

Y esta es una parte de `logs/processor.log`, con un objeto JSON por línea:

```json
{"time": "2026-12-28T16:33:28", "level": "WARNING", "message": "row_skipped", "line": 6, "ticket_id": "KLV-000005", "reason": "missing_columns"}
{"time": "2026-12-28T16:33:28", "level": "WARNING", "message": "row_skipped", "line": 79, "ticket_id": null, "reason": "missing_columns"}
{"time": "2026-12-28T16:33:30", "level": "WARNING", "message": "agent_timeout", "agent_id": "AGT-06", "seconds": 2.0}
```

Con un archivo que no existe:

```text
=== Incident Report Processor ===
Error: File not found: november.csv
```

Que un programa falle es normal. Lo que cuesta una mañana es que falle sin explicar nada.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio del Procesador de reportes de incidentes, en tu ordenador o en Codespaces. Si no terminaste ese proyecto, crea un repositorio desde la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de su [solución de referencia](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-report-file-processor/.learn/solution) y su [archivo CSV](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/python-incident-report-file-processor/data/incidents-kelvia.csv).

2. Actualiza `main` y crea la rama de este proyecto. Si limpiaste ese código en otra rama, únela antes a `main`:

   ```bash
   git switch main
   git pull
   git switch -c feature/harden-processor
   ```

3. Instala las librerías:

   ```bash
   uv add httpx pyyaml
   ```

4. Descarga el archivo dañado y los cuatro módulos que ya están escritos. Si algún comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening) y descarga los archivos desde ahí:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl -o data/incidents-kelvia-dirty.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/data/incidents-kelvia-dirty.csv
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/starter/{mock_api,models,fetcher,log_setup}.py"
   ```

   En PowerShell:

   ```powershell
   curl.exe -o data/incidents-kelvia-dirty.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/data/incidents-kelvia-dirty.csv
   curl.exe -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/starter/{mock_api,models,fetcher,log_setup}.py"
   ```

   | Archivo | Qué hace |
   | ------- | -------- |
   | `mock_api.py` | El directorio de agentes: un pequeño servidor que funciona en tu ordenador |
   | `models.py` y `fetcher.py` | Preguntan al directorio por muchos agentes a la vez. Si hiciste la **Consulta concurrente de agentes**, puedes usar los tuyos |
   | `log_setup.py` | Convierte cada mensaje del log en una línea de JSON |

5. Añade esta línea a `.gitignore`. Los logs son de cada ordenador, no del repositorio:

   ```text
   logs/
   ```

6. Guarda una copia de tus resultados actuales. La necesitarás al final:

   ```bash
   uv run main.py
   cp -r output output-before
   ```

   El programa muestra el mismo informe que en el proyecto anterior. Empieza así:

   ```text
   === Incident Report Processor ===
   Records read: 100
   Valid: 96
   Invalid: 4
   ```

   El segundo comando no muestra nada: crea la carpeta `output-before`.

7. En `main.py`, cambia `incidents-kelvia.csv` por `incidents-kelvia-dirty.csv` y ejecuta el programa. Se detiene con un error, y su última línea se parece a esta:

   ```text
   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf1 in position 6615: invalid continuation byte
   ```

   Ese es tu punto de partida. Deshaz el cambio.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Primero decide de qué tipo es cada problema. De eso depende lo que hace el programa:

| Problema | Qué hace el programa | Nivel del log |
| -------- | -------------------- | ------------- |
| Una fila está dañada | La salta y sigue | `WARNING` |
| Un agente no responde a tiempo | Muestra los tickets de ese agente en el equipo `Unknown` | `WARNING` |
| El directorio no está encendido | Muestra todos los tickets en el equipo `Unknown` | `ERROR` |
| El archivo CSV o el YAML no existe | Lo explica en una línea y se detiene | `ERROR` |
| El CSV no tiene registros o falta una columna | Lo explica en una línea y se detiene | `ERROR` |
| Falta una regla en el archivo YAML | Lo explica en una línea y se detiene | `ERROR` |

Trabaja por etapas. Cada una te deja con un programa que funciona, así que pruébalo antes de seguir.

### Etapa 1: Una función `main()` y cualquier archivo

- [ ] Mueve el código de `main.py` a una función llamada `main()`, y llámala dentro de `if __name__ == "__main__":`. Así otro archivo puede importar tu módulo sin ejecutarlo
- [ ] Deja que Raquel elija el archivo. `sys.argv` es la lista de palabras del comando: `sys.argv[1]` es la primera después de `main.py`. Si no la hay, usa el archivo de siempre

**Resultado esperado:** `uv run main.py` muestra lo mismo que antes. `uv run main.py data/incidents-kelvia-dirty.csv` sigue fallando.

### Etapa 2: Detenerse con una explicación

- [ ] En `loader.py`, comprueba que el archivo existe, que tiene todas las columnas y que el YAML tiene todas las reglas. Si no, lanza con `raise` un error con un mensaje claro
- [ ] En `main()`, captura ese error, muestra `Error:` con el mensaje y detente
- [ ] Termina con el código de salida 1, para que otros programas sepan que falló: `main()` devuelve `1`, y la última línea es `sys.exit(main())`. Cuando todo va bien, devuelve `0`

**Resultado esperado** de `uv run main.py data/november.csv`:

```text
=== Incident Report Processor ===
Error: File not found: november.csv
```

### Etapa 3: Saltar las filas dañadas

- [ ] En `loader.py`, separa las filas completas de las dañadas. De cada fila dañada, guarda solo su línea, su ID y el motivo:

  | Motivo | Cómo reconocerlo |
  | ------ | ---------------- |
  | `too_many_columns` | `csv.DictReader` guarda los valores que sobran en la clave `None` |
  | `missing_columns` | `csv.DictReader` rellena las columnas que faltan con el valor `None` |
  | `invalid_encoding` | Abre el archivo con `errors="replace"`: cada byte que no se puede leer se convierte en el carácter `"\ufffd"` |

- [ ] Muestra cuántas filas saltaste y cuáles son. `Records read` las incluye

**Resultado esperado:** los números del reto: 101 leídas, 6 saltadas, 91 válidas y 4 inválidas. Había 100 tickets, pero un salto de línea partió uno de ellos en dos filas.

### Etapa 4: El log

- [ ] Crea el logger al principio de `main()`: `logger = setup_logging(BASE / "logs" / "processor.log")`
- [ ] Registra el inicio y el final con `INFO`, cada fila saltada con `WARNING` y los errores que detienen el programa con `ERROR`
- [ ] Pon los datos en `extra`, no en el mensaje. Así un programa puede buscar por motivo:

  ```python
  logger.warning("row_skipped", extra={"line": 6, "ticket_id": "KLV-000005", "reason": "missing_columns"})
  ```

**Resultado esperado:** `logs/processor.log` tiene una línea por cada una de las 6 filas saltadas, y no hay ninguna `@` en el archivo.

### Etapa 5: Los tickets abiertos de cada equipo

- [ ] Enciende el directorio en una segunda terminal y déjala abierta: `uv run mock_api.py`. Cuando está listo, muestra `Agent directory ready at` y una dirección
- [ ] Escribe un módulo `teams.py`. Pregunta por los agentes que tienen tickets abiertos y devuelve el equipo de cada uno. Así se usa el fetcher:

  ```python
  async def ask_directory(agent_ids):
      async with httpx.AsyncClient(base_url="http://127.0.0.1:8000") as client:
          return await fetch_all(client, agent_ids)
  ```

- [ ] Registra cada agente con `timed_out=True`. Sus tickets van al equipo `Unknown`
- [ ] Si el directorio no está encendido, httpx lanza `httpx.ConnectError`. Regístralo y sigue
- [ ] Muestra los tickets abiertos de cada equipo, en orden alfabético

**Resultado esperado:** la sesión completa que aparece en el reto.

### Comprueba tu trabajo

- [ ] **Los resultados de siempre no cambian.** Ejecuta `uv run main.py` y compara `output` con `output-before`. Si este comando no muestra nada, son idénticos. Después borra `output-before`:

  ```bash
  git diff --no-index output-before output
  ```

- [ ] Detén el directorio con `Ctrl+C` y ejecuta el programa otra vez: el informe termina, con todos los tickets en `Unknown`
- [ ] Busca `@` en `output` y en `logs`. No debe haber resultados
- [ ] Borra una regla de `rules.yaml`: el programa te dice cuál falta. Después vuelve a ponerla

⚠️ **IMPORTANTE:** Captura solo los errores que esperas, por su nombre. `except:` y `except Exception:` también esconden tus propios fallos, y parecería que el programa funciona.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: En una fila dañada, **cualquier columna puede contener cualquier cosa**, incluso la del ID. Mira la línea 79 del archivo. Muestra y registra el ID solo si parece un ID.
>
> Nota: Las filas saltadas no están en `summary.json`. Sus campos son fijos porque otros proyectos lo leen, y `total_records` sigue siendo las válidas más las inválidas.
>
> Nota: `reader.line_num` te dice qué línea del archivo está leyendo `csv.DictReader`.
>
> Nota: En Windows, si el directorio no está encendido, puede que veas un timeout por cada agente en lugar de `ConnectError`. Las dos cosas son correctas.

---

## ✅ Qué vamos a evaluar

- [ ] Con el archivo de siempre, `summary.json` e `incidents_clean.json` son idénticos a los anteriores
- [ ] Con el archivo dañado, el programa termina y muestra 6 filas saltadas con su línea y su motivo
- [ ] Si falta un archivo, una columna o una regla, termina con un mensaje de una línea y código de salida 1, sin traceback
- [ ] El log es JSON, con una línea por fila saltada y los niveles correctos
- [ ] No hay emails en la pantalla, en `output` ni en el log
- [ ] El informe termina aunque algunos agentes no respondan o el directorio no esté encendido
- [ ] No hay ningún `except:` ni `except Exception:`

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `feature/harden-processor` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La salida completa con el archivo dañado
   - Tres líneas de tu log: una fila, un agente y un error que detiene el programa
   - Una frase: ¿qué problema decidiste **no** capturar y por qué?
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une el Pull Request a `main`. El siguiente proyecto de esta serie empieza ahí.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
