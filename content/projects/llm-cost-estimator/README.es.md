# Calculadora de costes de un LLM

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

Diego lleva una pequeña librería en línea. Quiere añadir un botón que resuma con IA las reseñas de cada libro. Antes de construir nada, su socia hizo la pregunta que nadie supo responder: "¿Cuánto nos va a costar al mes?".

Las empresas que ofrecen modelos de IA cobran por **tokens**, que son trozos pequeños de texto. Los tokens que envías son la **entrada** y los que el modelo escribe como respuesta son la **salida**. Cada uno tiene su propio precio, en dólares por **1 millón de tokens**.

Esto es lo que te pidió Diego:

> "Tengo dos modelos en mente. Escribiré cuántos tokens usa cada llamada, cuántas llamadas esperamos al día y los precios de cada modelo. Los precios los copio de sus páginas web, porque cambian a menudo, así que no los guardes en el programa.
>
> Después enséñame una tabla con el coste **por llamada, por día y por mes** de los dos modelos, y la diferencia entre ellos. Cuenta 30 días por mes.
>
> Una llamada puede costar menos de un céntimo. Si veo $0.00 pensaré que es gratis, así que muestra el coste por llamada con **6 decimales**. El resto, con 2.
>
> Y si escribo un número negativo por error, avísame y vuelve a preguntarme. El cero sí vale: algunos modelos solo leen texto y no escriben nada."

### Lo que verá Diego

Este es el comportamiento exacto que aprobó. Tu programa debe mostrar los mismos mensajes, en inglés, y los mismos números. El texto después de cada dos puntos es lo que escribe Diego. Los bordes de la tabla pueden verse un poco distintos en tu terminal.

**Sesión 1: un número rechazado**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: -4
The number cannot be negative. Try again.
Output tokens per call: 4000
Calls per day: 200

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00
Model B, input price: 1.00
Model B, output price: 4.00

                LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃   Model B ┃ Difference ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Per call  │ $0.048150 │ $0.016500 │  $0.031650 │
│ Per day   │     $9.63 │     $3.30 │      $6.33 │
│ Per month │   $288.90 │    $99.00 │    $189.90 │
└───────────┴───────────┴───────────┴────────────┘
```

Mira el resultado: el modelo A es más barato por token de entrada, pero cuesta casi el triple. Lo caro era la salida.

**Sesión 2: una llamada que cuesta menos de un céntimo**

```text
=== LLM Cost Estimator ===

Input tokens per call: 200
Output tokens per call: 50
Calls per day: 1000

Prices in dollars per 1 million tokens
Model A, input price: 0.10
Model A, output price: 0.40
Model B, input price: 0.25
Model B, output price: 1.20

                LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃   Model B ┃ Difference ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Per call  │ $0.000040 │ $0.000110 │  $0.000070 │
│ Per day   │     $0.04 │     $0.11 │      $0.07 │
│ Per month │     $1.20 │     $3.30 │      $2.10 │
└───────────┴───────────┴───────────┴────────────┘
```

### Cinco ejemplos para comprobar tus cálculos

| # | Tokens de entrada | Tokens de salida | Llamadas al día | Precios del modelo A (entrada / salida) | Precios del modelo B (entrada / salida) | Mes A | Mes B |
| - | ----------------: | ---------------: | --------------: | --------------------------------------- | --------------------------------------- | ----: | ----: |
| 1 | 1200 | 300 | 1000 | 0.50 / 1.50 | 3.00 / 15.00 | $31.50 | $243.00 |
| 2 | 200 | 50 | 1000 | 0.10 / 0.40 | 0.25 / 1.20 | $1.20 | $3.30 |
| 3 | 8000 | 0 | 2000 | 0.02 / 0 | 0.13 / 0 | $9.60 | $62.40 |
| 4 | 500 | 4000 | 200 | 0.30 / 12.00 | 1.00 / 4.00 | $288.90 | $99.00 |
| 5 | 100000 | 2000 | 50 | 2.50 / 10.00 | 1.25 / 5.00 | $405.00 | $202.50 |

Los precios son inventados para este proyecto.

Diego se reúne mañana con su socia. Dale un número que pueda defender.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Crea un archivo llamado `pricing.py` con este código:

   ```python
   TOKENS_PER_PRICE = 1_000_000


   def cost_of_tokens(tokens, price_per_million):
       return tokens * price_per_million / TOKENS_PER_PRICE
   ```

4. Abre `main.py` y sustituye su contenido por este código:

   ```python
   from pricing import cost_of_tokens

   print("=== LLM Cost Estimator ===")
   print()
   input_tokens = int(input("Input tokens per call: "))
   input_price = float(input("Model A, input price: "))
   print()
   print(f"Input cost per call: ${cost_of_tokens(input_tokens, input_price):.6f}")
   ```

5. Ejecútalo desde la terminal, en la carpeta del proyecto. Ya funciona: calcula el coste de los tokens de entrada de una llamada.

   ```bash
   uv run main.py
   ```

   ```text
   === LLM Cost Estimator ===

   Input tokens per call: 500
   Model A, input price: 0.30

   Input cost per call: $0.000150
   ```

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Trabaja por etapas. Cada una te deja un programa que funciona, así que pruébalo antes de seguir.

Al terminar, tu proyecto tendrá tres módulos, cada uno con una tarea:

| Archivo | Su tarea | Funciones |
| ------- | -------- | --------- |
| `pricing.py` | Todos los cálculos | `cost_of_tokens`, `cost_per_call`, `daily_cost`, `monthly_cost`, `cost_difference` |
| `display.py` | Cómo se ven los resultados | `format_money` y la tabla |
| `main.py` | Pedir los datos y llamar a los otros módulos | **Aquí no hay cálculos** |

### Etapa 1: El coste de una llamada

- [ ] Añade `cost_per_call(input_tokens, output_tokens, input_price, output_price)` a `pricing.py`. Reutiliza `cost_of_tokens`
- [ ] Pide los tokens de salida y el precio de salida en `main.py`

**Resultado esperado:**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: 4000

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00

Cost per call: $0.048150
```

### Etapa 2: Días, meses y números negativos

- [ ] Añade `daily_cost(cost_of_one_call, calls_per_day)` y `monthly_cost(cost_of_one_call, calls_per_day)` a `pricing.py`. Guarda los 30 días en una constante con nombre
- [ ] Crea `display.py` con `format_money(amount, decimals=2)`, que retorna un texto como `$288.90`
- [ ] Rechaza los números negativos y vuelve a preguntar, tantas veces como haga falta. Escribe una función para esto y así no repites el bucle en cada pregunta

**Resultado esperado:**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: -4
The number cannot be negative. Try again.
Output tokens per call: 4000
Calls per day: 200

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00

Cost per call: $0.048150
Cost per day: $9.63
Cost per month: $288.90
```

### Etapa 3: La tabla

- [ ] Instala `rich`, una librería que dibuja tablas en la terminal: `uv add rich`
- [ ] Prueba el ejemplo de abajo en un archivo aparte para ver cómo funciona una tabla
- [ ] Escribe una función en `display.py` que muestre los costes del modelo A en una tabla

```python
from rich.console import Console
from rich.table import Table

table = Table(title="Fruit prices")
table.add_column("Fruit")
table.add_column("Price", justify="right")
table.add_row("Apple", "$0.50")
table.add_row("Mango", "$1.20")

Console().print(table)
```

```text
  Fruit prices
┏━━━━━━━┳━━━━━━━┓
┃ Fruit ┃ Price ┃
┡━━━━━━━╇━━━━━━━┩
│ Apple │ $0.50 │
│ Mango │ $1.20 │
└───────┴───────┘
```

`table` es un valor que tiene sus propias funciones, a las que se llama con un punto. `add_column` crea una columna y `add_row` añade una fila, con un texto para cada columna. `justify="right"` alinea los números a la derecha.

**Resultado esperado**, con 1200 tokens de entrada, 300 de salida, 1000 llamadas al día y precios 0.50 y 1.50:

```text
    LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━┩
│ Per call  │ $0.001050 │
│ Per day   │     $1.05 │
│ Per month │    $31.50 │
└───────────┴───────────┘
```

### Etapa 4: El segundo modelo

- [ ] Pide los precios del modelo B. Los tokens y las llamadas son los mismos para los dos modelos
- [ ] Añade `cost_difference(cost_a, cost_b)` a `pricing.py`. La diferencia nunca es negativa
- [ ] Muestra los dos modelos y la diferencia en la tabla

**Resultado esperado:** el de la sesión 1.

### Comprueba tu trabajo

- [ ] Ejecuta las sesiones 1 y 2 y los cinco ejemplos, y compara los resultados
- [ ] Abre `main.py` y comprueba que no contiene cálculos
- [ ] Escribe tu propio `README.md` del proyecto: qué hace, cómo se ejecuta y un ejemplo con su resultado

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: variables, condicionales, bucles, funciones, módulos y `uv`. Los archivos, las listas y los diccionarios están fuera del alcance de este proyecto.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Si escribes algo que no es un número, como `abc`, el programa se detiene con un error. Es lo esperado: controlar ese error está fuera del alcance de este proyecto.

---

## ✅ Qué vamos a evaluar

- [ ] Un clon nuevo del repositorio funciona con `uv run main.py`, y `rich` está en `pyproject.toml`
- [ ] Los cinco ejemplos coinciden al céntimo
- [ ] Cada cálculo tiene su propia función en `pricing.py`
- [ ] `main.py` no contiene cálculos
- [ ] Los números negativos se rechazan y se vuelven a pedir, y el cero se acepta
- [ ] El coste por llamada muestra 6 decimales, y el resto 2
- [ ] La tabla compara los dos modelos y muestra la diferencia
- [ ] El proyecto tiene un `README.md` con un ejemplo

> Nota: No se evalúan el texto que no es un número ni los bordes de la tabla.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están `main.py`, `pricing.py`, `display.py`, `pyproject.toml`, `uv.lock` y tu `README.md`.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add LLM cost estimator"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
