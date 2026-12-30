# Buscador de tickets por ID ordenado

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

En Kelvia, el equipo de soporte recibe llamadas como esta: "Llamo por el ticket KLV-000042". Quien responde recorre la lista hasta que lo encuentra. Con 96 tickets es lento. La empresa espera llegar a los **100 000**.

Raquel, que dirige el equipo, te pide dos cosas:

> "Primero, una herramienta donde escriba el ID y vea el ticket. Si no existe, avísame.
>
> Segundo, necesito elegir cómo buscará cuando tengamos 100 000 tickets. Una persona del equipo de desarrollo dice que basta con recorrer la lista, porque los ordenadores son rápidos. Otra quiere mantener la lista ordenada, y una tercera quiere un diccionario. No quiero opiniones. **Enséñame los tiempos** y dime en una línea cuál eliges y por qué."

Vas a escribir las tres estrategias, medirlas con 1000 y 100 000 IDs y defender tu elección con una tabla.

### Lo que verá Raquel

```text
=== Ticket Lookup ===
Records loaded: 96

Ticket ID (or exit): klv-000042
KLV-000042 | 2026-10-22 | Mar Books | COMPLAINT | CLOSED
Customer unhappy with the tone of the reply

Ticket ID (or exit): KLV-000043
KLV-000043 not found.

Ticket ID (or exit): exit

=== Benchmark: 100 searches, times in milliseconds ===

  Items  Sort list  Build dict     Linear   Binary     Dict     Found
   1000      0.287       0.155      2.817    0.119    0.016  50/50/50
 100000     55.986      39.826    859.855    0.255    0.031  50/50/50
```

**Tus tiempos serán distintos**, porque dependen del ordenador. Lo importante es la comparación entre ellos.

- **Sort list** y **Build dict** son el coste de prepararse: se paga una vez, antes de la primera búsqueda.
- **Linear**, **Binary** y **Dict** son el tiempo de las mismas 100 búsquedas: 50 IDs que existen y 50 que no.
- **Found** muestra cuántos IDs encontró cada estrategia. Los tres números deben ser iguales.

Raquel decide mañana. Llévale una tabla, no una opinión.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Crea una carpeta llamada `data` con el archivo `incidents_clean.json`. Tienes dos opciones:
   - Si terminaste el **Procesador de reportes de incidentes**, copia el archivo de su carpeta `output`.
   - Si no, descárgalo con este comando. Si no funciona en tu ordenador, abre el enlace en el navegador y guarda el archivo:

     En Git Bash, macOS, Linux o Codespaces:

     ```bash
     curl -o data/incidents_clean.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/sorted-id-lookup-tool/data/incidents_clean.json
     ```

     En PowerShell:

     ```powershell
     curl.exe -o data/incidents_clean.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/sorted-id-lookup-tool/data/incidents_clean.json
     ```

4. Crea `make_ids.py`. Genera los IDs para la medición y no necesitas cambiarlo:

   ```python
   import random


   def make_ids(amount):
       """Return a list of ticket IDs in random order. The seed makes it repeatable."""
       ids = [f"KLV-{number:06d}" for number in range(1, amount + 1)]
       random.seed(6)
       random.shuffle(ids)
       return ids
   ```

5. Crea `loader.py`:

   ```python
   import json


   def load_records(path):
       with open(path, encoding="utf-8") as file:
           return json.load(file)
   ```

6. Abre `main.py` y sustituye su contenido por este código:

   ```python
   from pathlib import Path

   from loader import load_records

   BASE = Path(__file__).parent

   records = load_records(BASE / "data" / "incidents_clean.json")

   print("=== Ticket Lookup ===")
   print(f"Records loaded: {len(records)}")
   ```

7. Ejecútalo desde la terminal, en la carpeta del proyecto. Ya funciona: carga el archivo y cuenta los registros.

   ```bash
   uv run main.py
   ```

   ```text
   === Ticket Lookup ===
   Records loaded: 96
   ```

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Su tarea |
| ------- | -------- |
| `loader.py` | Leer el archivo JSON y retornar los registros ordenados por ID |
| `search.py` | Las tres estrategias de búsqueda |
| `make_ids.py` | Generar los IDs para la medición. Ya está escrito |
| `benchmark.py` | Medir y mostrar la tabla |
| `main.py` | Pedir los IDs y mostrar los tickets, y después la tabla |

Trabaja por etapas. Cada una te deja un programa que funciona, así que pruébalo antes de seguir.

### Etapa 1: Encontrar un ticket

- [ ] Ordena los registros por `ticket_id` al cargarlos y crea una lista solo con los IDs, en el mismo orden
- [ ] En `search.py`, escribe a mano una **búsqueda binaria**. Retorna la posición del ID, o `-1` si no está
- [ ] Pide IDs hasta que se escriba `exit`. Las minúsculas también valen: `"klv-000042".upper()` te da `"KLV-000042"`

Los IDs son texto, pero se pueden ordenar sin convertirlos. Todos tienen 6 dígitos, con ceros a la izquierda, así que el orden alfabético es el mismo que el numérico.

**Resultado esperado:**

```text
=== Ticket Lookup ===
Records loaded: 96

Ticket ID (or exit): klv-000042
KLV-000042 | 2026-10-22 | Mar Books | COMPLAINT | CLOSED
Customer unhappy with the tone of the reply

Ticket ID (or exit): KLV-000043
KLV-000043 not found.

Ticket ID (or exit): exit
```

### Etapa 2: Las otras dos estrategias

- [ ] Escribe una **búsqueda lineal**: recorre la lista desde el principio hasta encontrar el ID
- [ ] Escribe una función que cree un diccionario a partir de la lista, con el ID como clave y su posición como valor, y otra que **busque en el diccionario**
- [ ] Las tres búsquedas retornan lo mismo: la posición, o `-1`

**Resultado esperado** al probarlas con la lista `["KLV-000001", "KLV-000005", "KLV-000009"]`:

| ID | Lineal | Binaria | Diccionario |
| -- | -----: | ------: | ----------: |
| `KLV-000001` | 0 | 0 | 0 |
| `KLV-000009` | 2 | 2 | 2 |
| `KLV-000004` | -1 | -1 | -1 |

### Etapa 3: Medir

- [ ] En `benchmark.py`, genera 1000 y 100 000 IDs con `make_ids`
- [ ] Prepara los 100 IDs que vas a buscar: los 50 primeros de la lista y 50 que no existen, de `KLV-900000` a `KLV-900049`
- [ ] Mide por separado, con `time.perf_counter`, cuánto se tarda en ordenar la lista y en crear el diccionario
- [ ] Mide las mismas 100 búsquedas con cada estrategia y cuenta cuántos IDs encuentra
- [ ] Muestra la tabla

La búsqueda binaria necesita la lista ordenada. La lineal y el diccionario usan la lista tal como llega.

**Resultado esperado:** una tabla como la del reto, con `50/50/50` en la última columna de las dos filas.

### Etapa 4: La conclusión

- [ ] Ejecuta el programa 3 veces y comprueba que la comparación no cambia, aunque cambien los números
- [ ] Escribe el `README.md` de tu repositorio con tu tabla y **una conclusión de una línea**: qué estrategia recomiendas para 100 000 tickets y qué número de la tabla lo respalda

Estas preguntas pueden ayudarte:

- ¿Qué le pasa a cada tiempo cuando hay 100 veces más IDs?
- Si solo tuvieras que buscar **una vez**, ¿valdría la pena ordenar la lista o crear el diccionario?

### Comprueba tu trabajo

- [ ] Busca el primer ID, el último, uno que no existe y un texto vacío
- [ ] Busca `KLV-000043`. No está en el archivo, porque su registro no era válido

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: funciones, módulos, colecciones, archivos, ordenar, búsqueda lineal y binaria, y `time.perf_counter`. Las clases están fuera del alcance de este proyecto.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: `make_ids` retorna los IDs desordenados a propósito. Ordenar una lista que ya está ordenada es mucho más rápido, y la tabla engañaría.
>
> Nota: Los tiempos por debajo de 1 milisegundo cambian mucho de una ejecución a otra, porque el ordenador hace otras cosas a la vez. No bases tu conclusión en una diferencia pequeña entre ellos.
>
> Nota: Una función puede recibir otra función, como viste con `key=`. Así, una sola función puede medir las tres estrategias.

---

## ✅ Qué vamos a evaluar

- [ ] El programa se ejecuta con `uv run main.py` y encuentra un ticket por su ID
- [ ] Un ID que no existe muestra `not found` y el programa continúa
- [ ] La búsqueda binaria está escrita a mano y funciona con el primer ID, el último y uno que no existe
- [ ] Las tres estrategias encuentran los mismos IDs
- [ ] El tiempo de preparación se mide aparte del tiempo de búsqueda
- [ ] El README tiene la tabla de resultados con 1000 y 100 000 IDs
- [ ] La conclusión ocupa una línea y se apoya en la tabla

> Nota: No se evalúan los tiempos exactos, porque cambian en cada ordenador.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus archivos de Python, `data/incidents_clean.json` y el `README.md` con tu tabla y tu conclusión.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add sorted ID lookup tool"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
