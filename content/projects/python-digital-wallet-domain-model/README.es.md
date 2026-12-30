# Modelo de dominio de una billetera digital en Python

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

Kite es una nueva app para personas que trabajan con clientes de varios países. Cada persona tiene una **billetera** con varias **cuentas**, una o más por cada moneda, y puede mover dinero entre ellas. La empresa ya tiene diseñadas las pantallas, pero nadie ha decidido cómo representará el programa el dinero, las cuentas y las transacciones.

Omar, que dirige el proyecto, te pide esa primera versión:

> "Antes del código quiero un **diagrama**: qué clases hay, qué datos guardan y cómo se relacionan. Si el diagrama está mal, el código también lo estará.
>
> Después quiero las clases en Python y un programa pequeño que cargue un cliente desde un **archivo JSON** y ejecute algunas operaciones: **depositar, retirar y transferir** entre cuentas del mismo cliente.
>
> Todas las operaciones quedan registradas, también las que fallan. Si no hay saldo suficiente, o el importe es cero o negativo, el dinero no se mueve, pero quiero ver el intento en el historial como `failed`. La conversión de monedas vendrá después: por ahora, una transferencia entre monedas distintas también **falla**.
>
> En nuestro último proyecto usamos números decimales para el dinero y se perdieron céntimos. Aquí, **guarda siempre los céntimos como números enteros**: `50000` son 500.00."

### Lo que verá Omar

Con los datos de ejemplo, tu programa debe mostrar exactamente esto:

```text
=== Wallet of Ana Torres ===

Opening balances
ACC-EUR-1    500.00 EUR
ACC-EUR-2    120.50 EUR
ACC-USD-1    200.00 USD

Operations
TX-0001 2026-03-02 deposit     150.25 EUR  completed
TX-0002 2026-03-03 withdrawal   45.00 USD  completed
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0004 2026-03-05 withdrawal  999.00 USD  failed
TX-0005 2026-03-06 transfer     10.00 EUR  failed
TX-0006 2026-03-07 deposit       0.00 EUR  failed

Final balances
ACC-EUR-1    450.25 EUR
ACC-EUR-2    320.50 EUR
ACC-USD-1    155.00 USD

History of ACC-EUR-1
TX-0001 2026-03-02 deposit     150.25 EUR  completed
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0006 2026-03-07 deposit       0.00 EUR  failed

History of ACC-EUR-2
TX-0003 2026-03-04 transfer    200.00 EUR  completed
TX-0005 2026-03-06 transfer     10.00 EUR  failed

History of ACC-USD-1
TX-0002 2026-03-03 withdrawal   45.00 USD  completed
TX-0004 2026-03-05 withdrawal  999.00 USD  failed
```

Omar se reúne con el equipo el lunes. Si el modelo está claro, todos construirán sobre él.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Crea una carpeta llamada `data` y, dentro, el archivo `wallet.json`:

   ```json
   {
     "user": { "id": "USR-01", "name": "Ana Torres", "country": "ES" },
     "accounts": [
       { "id": "ACC-EUR-1", "currency": "EUR", "balance_cents": 50000 },
       { "id": "ACC-EUR-2", "currency": "EUR", "balance_cents": 12050 },
       { "id": "ACC-USD-1", "currency": "USD", "balance_cents": 20000 }
     ],
     "operations": [
       { "type": "deposit", "date": "2026-03-02", "to": "ACC-EUR-1", "amount_cents": 15025 },
       { "type": "withdrawal", "date": "2026-03-03", "from": "ACC-USD-1", "amount_cents": 4500 },
       { "type": "transfer", "date": "2026-03-04", "from": "ACC-EUR-1", "to": "ACC-EUR-2", "amount_cents": 20000 },
       { "type": "withdrawal", "date": "2026-03-05", "from": "ACC-USD-1", "amount_cents": 99900 },
       { "type": "transfer", "date": "2026-03-06", "from": "ACC-EUR-2", "to": "ACC-USD-1", "amount_cents": 1000 },
       { "type": "deposit", "date": "2026-03-07", "to": "ACC-EUR-1", "amount_cents": 0 }
     ]
   }
   ```

4. Crea `loader.py`:

   ```python
   import json
   from pathlib import Path


   def load_data(path: Path) -> dict:
       with open(path, encoding="utf-8") as file:
           return json.load(file)
   ```

5. Abre `main.py` y sustituye su contenido por este código:

   ```python
   from pathlib import Path

   from loader import load_data

   BASE = Path(__file__).parent

   data = load_data(BASE / "data" / "wallet.json")

   print(f"=== Wallet of {data['user']['name']} ===")
   ```

6. Ejecútalo desde la terminal, en la carpeta del proyecto. Ya funciona: carga el archivo y muestra el nombre del cliente.

   ```bash
   uv run main.py
   ```

   ```text
   === Wallet of Ana Torres ===
   ```

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

### Las reglas del modelo

- Un **usuario** (`User`) tiene un ID, un nombre y un país.
- Una **billetera** (`Wallet`) pertenece a un usuario y tiene una o más cuentas. Ejecuta las operaciones y numera las transacciones: `TX-0001`, `TX-0002`...
- Una **cuenta** (`Account`) tiene un ID, una moneda, un saldo en céntimos y su historial de transacciones.
- Una **transacción** (`Transaction`) tiene un ID, una fecha, un tipo (`deposit`, `withdrawal` o `transfer`), un importe en céntimos, una moneda, la cuenta de origen, la cuenta de destino y un estado (`completed` o `failed`). Un depósito no tiene origen y un retiro no tiene destino.

| Operación | Falla cuando |
| --------- | ------------ |
| Depósito | El importe es cero o negativo |
| Retiro | El importe es cero o negativo, o no hay saldo suficiente |
| Transferencia | Lo mismo que en un retiro, o las monedas son distintas, o es la misma cuenta |

Una transferencia completada aparece en el historial de las dos cuentas. Una fallida aparece solo en la cuenta de origen.

Trabaja por etapas. Cada una te deja algo que puedes comprobar antes de seguir.

### Etapa 1: El diagrama

- [ ] Dibuja un diagrama con las cuatro clases, sus datos con tipos, sus métodos principales y las relaciones entre ellas
- [ ] Escríbelo en el `README.md` de tu repositorio con Mermaid. GitHub lo dibuja por ti

Tú decides las clases, sus datos y sus relaciones. Para el código de Mermaid puedes apoyarte en la IA, porque aprender su sintaxis no es parte de este proyecto. Después comprueba que el diagrama dice lo que decidiste.

Así se escribe un diagrama con dos clases, para otro problema:

````markdown
```mermaid
classDiagram
    class Library {
      +str name
      +list~Book~ books
      +add_book() None
    }
    class Book {
      +str title
      +int pages
    }
    Library "1" --> "0..*" Book : books
```
````

`"1" --> "0..*"` significa que una biblioteca tiene cero o más libros.

**Resultado esperado:** GitHub muestra cuatro cajas conectadas con líneas.

### Etapa 2: Las clases

- [ ] Crea `models.py` con las cuatro clases como dataclasses. Todos los campos tienen un tipo
- [ ] Una cuenta nueva empieza con saldo 0 y un historial vacío

Una lista vacía no puede ser un valor por defecto en una dataclass, porque todos los objetos compartirían la misma lista. Escríbelo así y cada objeto tendrá la suya:

```python
from dataclasses import dataclass, field


@dataclass
class Library:
    name: str
    books: list[str] = field(default_factory=list)
```

**Resultado esperado** cuando pruebas tu clase en un archivo aparte:

```python
from models import Account

first = Account("ACC-1", "EUR")
second = Account("ACC-2", "EUR", 5000)
print(first)
print(second)
print(first.transactions is second.transactions)
```

```text
Account(id='ACC-1', currency='EUR', balance_cents=0, transactions=[])
Account(id='ACC-2', currency='EUR', balance_cents=5000, transactions=[])
False
```

### Etapa 3: Cargar el JSON

- [ ] Añade a `loader.py` una función que convierta los datos en objetos y retorne un `Wallet`
- [ ] Crea `display.py` con una función que convierta céntimos en texto, como `500.00 EUR`, y otra que muestre los saldos

**Resultado esperado:**

```text
=== Wallet of Ana Torres ===

Opening balances
ACC-EUR-1    500.00 EUR
ACC-EUR-2    120.50 EUR
ACC-USD-1    200.00 USD
```

### Etapa 4: Las operaciones

- [ ] Añade los métodos `deposit`, `withdraw` y `transfer`. Cada uno comprueba las reglas, cambia los saldos solo si se cumplen, y siempre registra y retorna la transacción
- [ ] Ejecuta en orden las operaciones del archivo JSON y muestra cada una
- [ ] Muestra los saldos finales y el historial de cada cuenta

**Resultado esperado:** la sesión completa que aparece en el reto.

### Comprueba tu trabajo

- [ ] Suma todos los saldos en EUR antes y después de una transferencia. El total debe ser el mismo
- [ ] Prueba una transferencia a la misma cuenta y un retiro de un importe negativo. Las dos fallan y ningún saldo cambia
- [ ] Retira el saldo exacto de una cuenta. Funciona, y el saldo queda en 0
- [ ] Compara tu diagrama con tu código. Si algo cambió por el camino, actualiza el diagrama

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: funciones, módulos, colecciones, archivos, clases, type hints y dataclasses. Las fechas son texto y llegan en los datos.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento. El diagrama de Mermaid es la excepción: la IA puede escribirlo por ti.

> Nota: Todas las funciones y métodos necesitan tipos en sus parámetros y en su valor de retorno. Si no retorna nada, escribe `-> None`.
>
> Nota: En una dataclass, los campos sin valor por defecto van primero.

---

## ✅ Qué vamos a evaluar

- [ ] El README del repositorio tiene un diagrama de clases y coincide con el código
- [ ] El programa se ejecuta con `uv run main.py` y muestra el resultado esperado
- [ ] Las cuatro clases son dataclasses y todos los campos tienen tipos
- [ ] Todas las funciones y métodos tienen tipos en sus parámetros y en su valor de retorno
- [ ] El dinero se guarda en céntimos, como números enteros
- [ ] Una operación que falla no cambia ningún saldo y queda registrada como `failed`
- [ ] Una transferencia no cambia el dinero total de su moneda
- [ ] Cada cuenta tiene su propio historial

> Nota: La conversión entre monedas no forma parte de este proyecto.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus cuatro archivos de Python, `data/wallet.json` y el `README.md` con tu diagrama.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add digital wallet domain model"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
