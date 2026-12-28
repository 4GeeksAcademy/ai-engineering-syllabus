# Limpia tu código Python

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

Dos de tus programas funcionan: el **Procesador de reportes de incidentes** y el **Modelo de dominio de una billetera digital**. El próximo lunes, Bruno entra en el equipo y los va a continuar. Tú no estarás para responder a sus preguntas.

Bruno solo ha pedido tres cosas:

> "Puedo leer código que no he escrito. Lo que no puedo es adivinar.
>
> Quiero que cada función me diga **qué hace** antes de leer cómo lo hace. Quiero que los dos proyectos sigan **las mismas reglas**, para no tener que acostumbrarme a dos estilos. Y quiero que el **historial** me cuente qué cambió: si veo un commit llamado `fixes` con 400 líneas, ni lo abro.
>
> Y, por favor, limpia el código, pero **no cambies lo que hace**."

Usarás dos herramientas que los equipos profesionales ejecutan en cada cambio:

| Herramienta | Qué hace |
| ----------- | -------- |
| **ruff** | Lee el código y te dice qué no cumple las reglas: imports sin usar, nombres, líneas largas, docstrings que faltan |
| **pyright** | Comprueba los tipos: por ejemplo, que no pases un texto a una función que espera un número |

### Lo que verá Bruno

En los dos proyectos:

```text
$ uv run ruff check
All checks passed!
$ uv run pyright
0 errors, 0 warnings, 0 informations
```

Y un historial que puede leer:

```text
docs: add docstrings to the report module
docs: add docstrings to the validator module
refactor: add type hints to the loader module
style: split long lines
chore: add ruff and pyright
```

---

## 🌱 Cómo iniciar el proyecto

Haz estos pasos primero en el **Procesador de reportes de incidentes**. Cuando lo termines, repítelos en el **Modelo de dominio de una billetera digital**.

1. Abre **tu** repositorio, en Codespaces o en tu ordenador.

2. Actualiza `main` y crea la rama de este proyecto:

   ```bash
   git switch main
   git pull
   git switch -c chore/clean-code
   ```

3. Guarda lo que hace ahora el programa. Lo necesitarás para comprobar que nada ha cambiado:

   ```bash
   uv run main.py > before.txt
   ```

4. Instala las herramientas. `--dev` significa que las necesitas para desarrollar, pero no para ejecutar el programa:

   ```bash
   uv add --dev ruff pyright
   ```

5. Añade esto al final de `pyproject.toml`:

   ```toml
   [tool.ruff.lint]
   select = ["E", "F", "I", "N", "D"]
   ignore = ["D100", "D104"]

   [tool.ruff.lint.pydocstyle]
   convention = "google"
   ```

   | Reglas | Qué comprueban |
   | ------ | -------------- |
   | `E` | Estilo: espacios y líneas de más de 88 caracteres |
   | `F` | Errores probables: nombres que no existen, e imports y variables que nadie usa |
   | `I` | El orden de los imports |
   | `N` | Nombres: `snake_case` para funciones y `PascalCase` para clases |
   | `D` | Docstrings. `D100` y `D104` se ignoran, así que los módulos no necesitan uno |

6. Ejecuta las dos herramientas y apunta cuántos avisos tienes:

   ```bash
   uv run ruff check --statistics
   uv run pyright
   ```

   Este es el resultado de un Procesador de reportes de incidentes. El tuyo será distinto:

   ```text
   13	D103	undocumented-public-function
    1	E501	line-too-long
   Found 14 errors.
   ```

7. Haz tu primer commit, solo con las herramientas:

   ```bash
   git add pyproject.toml uv.lock
   git commit -m "chore: add ruff and pyright"
   ```

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Después de cada etapa, ejecuta el programa y haz un commit. Si algo se rompe, sabrás exactamente qué cambio lo hizo.

### Etapa 1: Lo que puede arreglar la herramienta

- [ ] Ejecuta `uv run ruff check --fix`. Arregla los problemas seguros, como el orden de los imports
- [ ] Lee lo que cambió con `git diff` antes de hacer el commit

**Resultado esperado:** menos avisos que antes, o los mismos si no había nada seguro que arreglar.

### Etapa 2: Lo que tienes que arreglar tú

- [ ] Divide las líneas largas para que se lean mejor, no solo para que sean más cortas. A veces una variable con un buen nombre es mejor que un salto de línea
- [ ] Cambia los nombres que señala ruff, **en todos los sitios donde los usas**
- [ ] Borra lo que nadie usa

**Resultado esperado:** en `uv run ruff check --statistics` solo quedan las reglas `D`.

### Etapa 3: Docstrings

- [ ] Escribe un docstring para cada clase, método y función públicos. Si el nombre empieza por `_`, es privado y no lo necesita

Un docstring útil dice lo que el nombre no dice:

```python
# It repeats the name: Bruno learns nothing
def average_score(records):
    """Average score."""


# It answers what Bruno would ask
def average_score(records):
    """Return the average of the records that have a score, or None."""
```

- [ ] Si no puedes explicar una función en una frase, probablemente hace dos cosas. Apúntalo para más adelante: este proyecto no cambia la lógica

**Resultado esperado:** `uv run ruff check` muestra `All checks passed!`

### Etapa 4: Tipos que pyright pueda comprobar

Pyright solo puede encontrar un error si sabe qué espera cada función. La billetera ya tiene type hints, pero el procesador de incidentes probablemente no.

- [ ] En el procesador de incidentes, añade type hints a los parámetros y al valor de retorno de las funciones públicas
- [ ] Ejecuta `uv run pyright` y arregla lo que encuentre. Usa su configuración normal, no el modo `strict`

**Resultado esperado:** `0 errors`. Para ver que funciona, pasa un texto a una función que espera una lista: pyright te avisa sin ejecutar el programa. Después deshaz el cambio.

### Etapa 5: El segundo proyecto

- [ ] Repite todo en el Modelo de dominio de una billetera digital, con las mismas reglas

### Comprueba tu trabajo

- [ ] Comprueba que los dos programas hacen lo mismo que antes. Si este comando no muestra nada, no hay diferencias. Después borra los dos archivos de texto:

  ```bash
  uv run main.py > after.txt
  git diff --no-index before.txt after.txt
  ```

- [ ] Lee tu historial con `git log --oneline`. ¿Sabes qué hace cada commit sin abrirlo?

⚠️ **IMPORTANTE:** No silencies un aviso con `# noqa` ni con `# type: ignore`. Si crees que la herramienta se equivoca, explícalo en el Pull Request.

⚠️ **IMPORTANTE:** Escribe tú los docstrings. Puedes usar la IA para hacer consultas, como qué significa una regla, pero no le pidas que arregle el código ni que escriba los docstrings por ti. Quien sabe por qué existe cada función eres tú.

> Nota: El código de cada regla es su mejor término de búsqueda. `uv run ruff rule E501` te la explica, con un ejemplo.
>
> Nota: Si no tienes uno de los dos proyectos, usa otro proyecto tuyo de Python con al menos dos módulos, y dilo en el Pull Request.

---

## ✅ Qué vamos a evaluar

- [ ] `uv run ruff check` pasa en los dos proyectos, con las reglas de esta página
- [ ] `uv run pyright` muestra 0 errores en los dos proyectos
- [ ] Las funciones públicas del procesador de incidentes tienen type hints
- [ ] Los docstrings dicen algo que el nombre no dice
- [ ] No hay ningún `# noqa` ni `# type: ignore` sin explicación
- [ ] Los programas hacen lo mismo que antes
- [ ] Cada rama tiene al menos 4 commits, con un tipo de cambio en cada uno

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request en el **Procesador de reportes de incidentes**.

1. **Sube tu rama** `chore/clean-code` en los dos repositorios y abre un Pull Request hacia `main` en cada uno. En la descripción del procesador de incidentes, incluye:
   - El enlace al Pull Request del Modelo de dominio de una billetera digital
   - Cuántos avisos tenía cada proyecto al principio
   - El docstring que más te costó escribir y por qué
2. **Comprueba que son públicos.** Abre las URL de los dos Pull Requests en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el botón del **avión de papel**, en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Cuando revisen tu trabajo, une los dos Pull Requests a `main`. Continuarás el procesador de incidentes en otro proyecto, que empieza ahí.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
