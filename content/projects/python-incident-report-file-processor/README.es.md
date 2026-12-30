# Procesador de reportes de incidentes en Python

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

Kelvia atiende tickets de soporte de tiendas online. Cada mes, su sistema de tickets exporta un archivo con todos los incidentes. Raquel, que dirige el equipo de soporte, lo abre en una hoja de cálculo, borra las filas con errores, cuenta a mano y escribe un resumen. Le lleva toda una mañana, y el mes pasado borró una fila que estaba bien.

Te pidió un programa que lo haga siempre de la misma forma:

> "Yo te doy el archivo CSV y tú me das un **resumen**. Cuántos registros están bien, cuántos están mal y por qué, cuántos hay de cada categoría y estado, y la satisfacción media.
>
> También quiero **alertas**. Si la media baja de 4.0 o hay más de 25 tickets abiertos, necesito saberlo. Pero esos límites cambian y yo no sé programar: deja que los cambie en un **archivo de configuración**.
>
> Guarda también los **registros limpios** en otro archivo. Los usarán otros equipos, así que los números deben ser números.
>
> Hay algo que no es negociable: el archivo tiene los **emails** de nuestros clientes. Comprueba que están, pero no pueden aparecer en ningún resultado, ni en la pantalla ni en los archivos. Y no cambies nunca el archivo original."

### Lo que verá Raquel

```text
=== Incident Report Processor ===
Records read: 100
Valid: 96
Invalid: 4
- KLV-000012: invalid_agent_id
- KLV-000043: invalid_category
- KLV-000071: invalid_email
- KLV-000088: missing_score

Alerts: 2
- Average score 3.45 is below the minimum of 4.0
- 29 open tickets, over the maximum of 25

Files saved in output: summary.json, incidents_clean.json
```

El programa también crea dos archivos. Los nombres, los campos y su orden son fijos, porque otros proyectos los van a leer.

**`output/summary.json`**

```json
{
  "total_records": 100,
  "valid_records": 96,
  "invalid_records": 4,
  "invalid_by_reason": {
    "missing_client_company": 0,
    "invalid_category": 1,
    "invalid_description": 0,
    "invalid_agent_id": 1,
    "invalid_status": 0,
    "invalid_email": 1,
    "missing_score": 1,
    "invalid_score": 0
  },
  "by_category": {
    "DELIVERY": 31,
    "RETURN": 23,
    "BILLING": 17,
    "TECHNICAL": 14,
    "COMPLAINT": 11
  },
  "by_status": {
    "OPEN": 29,
    "CLOSED": 53,
    "DISCARDED": 14
  },
  "average_score": 3.45,
  "alerts": [
    "Average score 3.45 is below the minimum of 4.0",
    "29 open tickets, over the maximum of 25"
  ]
}
```

**`output/incidents_clean.json`**: una lista con los 96 registros válidos. Estos son dos de ellos:

```json
[
  {
    "ticket_id": "KLV-000001",
    "date": "2026-10-14",
    "client_company": "Alba Beauty",
    "category": "DELIVERY",
    "description": "Order arrived two days after the promised date",
    "agent_id": "AGT-07",
    "status": "CLOSED",
    "satisfaction_score": 1
  },
  {
    "ticket_id": "KLV-000006",
    "date": "2026-10-26",
    "client_company": "Oslo Living",
    "category": "RETURN",
    "description": "Return rejected without an explanation",
    "agent_id": "AGT-06",
    "status": "OPEN",
    "satisfaction_score": null
  }
]
```

Raquel tiene la próxima reunión mensual el viernes. Esta vez quiere llevar los números sin perder una mañana.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Crea tres carpetas en tu proyecto: `data`, `config` y `output`. Después, descarga el archivo de incidentes en `data` con este comando. Si no funciona en tu ordenador, abre el enlace en el navegador y guarda el archivo:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl -o data/incidents-kelvia.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-report-file-processor/data/incidents-kelvia.csv
   ```

   En PowerShell:

   ```powershell
   curl.exe -o data/incidents-kelvia.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-report-file-processor/data/incidents-kelvia.csv
   ```

4. Crea `config/rules.yaml` con las reglas de Raquel:

   ```yaml
   valid_categories:
     - DELIVERY
     - RETURN
     - BILLING
     - TECHNICAL
     - COMPLAINT
   valid_statuses:
     - OPEN
     - CLOSED
     - DISCARDED
   min_description_length: 5
   score_range:
     min: 1
     max: 5
   alerts:
     min_average_score: 4.0
     max_open_tickets: 25
   ```

5. Crea `loader.py`:

   ```python
   import csv


   def load_rows(path):
       with open(path, encoding="utf-8", newline="") as file:
           return list(csv.DictReader(file))
   ```

6. Abre `main.py` y sustituye su contenido por este código:

   ```python
   from pathlib import Path

   from loader import load_rows

   BASE = Path(__file__).parent

   rows = load_rows(BASE / "data" / "incidents-kelvia.csv")

   print("=== Incident Report Processor ===")
   print(f"Records read: {len(rows)}")
   ```

7. Ejecútalo desde la terminal, en la carpeta del proyecto. Ya funciona: lee el archivo y cuenta los registros.

   ```bash
   uv run main.py
   ```

   ```text
   === Incident Report Processor ===
   Records read: 100
   ```

> ⚠️ **Sobre los emails:** los datos de este archivo son ficticios, así que puedes subirlo a tu repositorio público. Un archivo real de clientes **nunca** se sube a GitHub, ni por un momento.

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Tu programa es un pequeño pipeline: entran archivos, salen archivos, y cada módulo tiene una tarea.

| Archivo | Su tarea |
| ------- | -------- |
| `loader.py` | Leer el CSV y el YAML |
| `validator.py` | Encontrar los problemas de cada fila y limpiar las válidas |
| `report.py` | Contar, calcular la media y encontrar las alertas |
| `writer.py` | Guardar los archivos JSON |
| `main.py` | Llamar a los otros módulos en orden y mostrar el resultado |

### Las reglas de validación

Un registro es válido cuando no tiene problemas. Un registro puede tener más de uno: cuéntalos todos.

| Motivo | Cuándo ocurre |
| ------ | ------------- |
| `missing_client_company` | La empresa está vacía |
| `invalid_category` | La categoría no está en la lista del archivo YAML |
| `invalid_description` | La descripción es más corta que el mínimo del archivo YAML |
| `invalid_agent_id` | No es `AGT-` seguido de dos dígitos, como `AGT-07` |
| `invalid_status` | El estado no está en la lista del archivo YAML |
| `invalid_email` | No hay ninguna `@` |
| `missing_score` | El ticket está en `CLOSED` y no tiene puntuación |
| `invalid_score` | Hay puntuación, pero no es un número entero dentro del rango del archivo YAML |

Una puntuación vacía en un ticket que no está en `CLOSED` es correcta.

Trabaja por etapas. Cada una te deja un programa que funciona, así que pruébalo antes de seguir.

### Etapa 1: Leer las reglas

- [ ] Instala la librería que lee YAML: `uv add pyyaml`. En el código se importa como `yaml`
- [ ] Añade a `loader.py` una función que lea `config/rules.yaml`
- [ ] Imprime las reglas una vez para ver cómo llegan, y después borra esa línea

**Resultado esperado** de `print(rules["alerts"])`:

```text
{'min_average_score': 4.0, 'max_open_tickets': 25}
```

### Etapa 2: Encontrar los registros incorrectos

- [ ] En `validator.py`, escribe una función que reciba una fila y las reglas, y retorne una lista con sus problemas. Una lista vacía significa que el registro es válido
- [ ] Separa las filas válidas de las inválidas
- [ ] Muestra el ID y los problemas de cada registro inválido

**Resultado esperado:**

```text
=== Incident Report Processor ===
Records read: 100
Valid: 96
Invalid: 4
- KLV-000012: invalid_agent_id
- KLV-000043: invalid_category
- KLV-000071: invalid_email
- KLV-000088: missing_score
```

### Etapa 3: Guardar los registros limpios

- [ ] Convierte cada fila válida en un diccionario nuevo, sin `customer_email`
- [ ] Convierte la puntuación en un número entero. Una puntuación vacía pasa a ser `None`, que JSON escribe como `null`
- [ ] En `writer.py`, escribe una función que guarde los datos en un archivo JSON

**Resultado esperado:** `output/incidents_clean.json` tiene 96 registros y se ven como los dos ejemplos de arriba.

### Etapa 4: El resumen y las alertas

- [ ] Cuenta los problemas, las categorías y los estados. El resumen los muestra todos, aunque valgan 0
- [ ] Calcula la puntuación media con 2 decimales, solo con los registros válidos que tienen puntuación
- [ ] Compara los resultados con los límites del archivo YAML y crea las alertas
- [ ] Guarda `output/summary.json`

**Resultado esperado:** la sesión completa y el resumen que aparecen en el reto.

### Comprueba tu trabajo

- [ ] Compara tu `summary.json` con el de arriba, número por número
- [ ] Cambia `max_open_tickets` a `30` en el archivo YAML y vuelve a ejecutar el programa: desaparece una alerta sin tocar el código. Después, vuelve a poner `25`
- [ ] Busca `@` en los archivos de `output`. No debe haber resultados
- [ ] Entra en otra carpeta con `cd output` y ejecuta `uv run ../main.py`. Debe seguir encontrando sus archivos

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: variables, condicionales, bucles, funciones, módulos, colecciones y archivos con `pathlib`, `with open`, `csv`, `json` y `yaml`.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Todo lo que lees de un CSV es texto, también los números. Antes de usar `int()`, comprueba que el texto solo tiene dígitos: `"5".isdigit()` es `True`, y `"".isdigit()` y `"4.5".isdigit()` son `False`.
>
> Nota: `"AGT-07".startswith("AGT-")` es `True`.
>
> Nota: Si un texto tiene acentos, `json.dump` los escribe como códigos. Con `ensure_ascii=False` los escribe tal como son.

---

## ✅ Qué vamos a evaluar

- [ ] El programa se ejecuta con `uv run main.py`, y `pyyaml` está en `pyproject.toml`
- [ ] `output/summary.json` coincide con la referencia: los mismos campos y los mismos números
- [ ] `output/incidents_clean.json` tiene 96 registros, con la puntuación como número o `null`
- [ ] No hay emails en los archivos de salida ni en la pantalla
- [ ] El archivo CSV original no cambia
- [ ] Cambiar un límite en `rules.yaml` cambia las alertas sin tocar el código
- [ ] Las rutas no dependen de la carpeta desde la que ejecutas el programa
- [ ] Leer, validar, resumir y escribir están en módulos separados

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus cinco archivos de Python, `pyproject.toml`, `uv.lock` y las carpetas `data`, `config` y `output`.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add incident report processor"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
