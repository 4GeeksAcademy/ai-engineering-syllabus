# API de catálogo de productos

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

**Trastero** es una tienda online que vende artículos para el hogar. Tiene 40 proveedores, y cada uno envía sus productos a su manera. Esto llegó esta mañana:

> `SARTEN ALUMINIO 28CM ANTIADHERENTE. APTA INDUCCION / GAS / VITRO. MANGO DESMONTABLE. GARANTIA 2 AÑOS`

Y esto también:

> `vase, white`

Noa, responsable del catálogo, te escribe:

> "Alguien de mi equipo reescribe esto a mano, producto por producto: una descripción que se entienda, la categoría y unas etiquetas. No llegamos a más de 20 al día, y hay 600 esperando. ¿Podría proponerlo un modelo y que decidamos nosotros? Lo tienen que poder usar la web, nuestra pantalla interna y la app. **Y, por favor: que nadie de fuera vea lo que nos cuesta cada producto.**"

Si lo necesitan tres programas, la respuesta es una **API**. La construirás con tu agente: guarda los productos y, cuando alguien lo pide, prepara una sugerencia con un modelo de lenguaje.

### Lo que verá Noa

Pide una sugerencia del producto 4, y la API responde con `201`:

```json
{
  "id": 1,
  "product_id": 4,
  "description": "Sartén de aluminio antiadherente de 28 cm, apta para inducción, gas y vitrocerámica. El mango se desmonta.",
  "category": "kitchen",
  "tags": ["sartén", "antiadherente", "inducción"]
}
```

Es un ejemplo: tu modelo escribirá otra cosa. El texto original del proveedor sigue ahí, y la sugerencia se guarda a su lado.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), llámala `product-catalog-api`, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** haz clic en _Code → Codespaces → Create codespace on main_. Ya está todo instalado.

3. Instala las librerías. `uvicorn` es el servidor, y `httpx2` es lo que usan los tests para enviar peticiones:

   ```bash
   uv add fastapi uvicorn openai python-dotenv
   uv add --dev pytest httpx2 ruff pyright
   ```

4. Descarga los archivos que te damos. Si algún comando no funciona, abre la [carpeta `starter`](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/product-catalog-api/starter) y descárgalos desde ahí:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   BASE=https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/product-catalog-api/starter
   curl -o .env.example $BASE/.env.example
   curl -o load_products.py $BASE/load_products.py
   curl --create-dirs -o data/products.json $BASE/data/products.json
   curl --create-dirs -o tests/conftest.py $BASE/tests/conftest.py
   curl -o tests/test_products.py $BASE/tests/test_products.py
   curl -o tests/test_enrich.py $BASE/tests/test_enrich.py
   ```

   En PowerShell:

   ```powershell
   $BASE="https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/product-catalog-api/starter"
   curl.exe -o .env.example $BASE/.env.example
   curl.exe -o load_products.py $BASE/load_products.py
   curl.exe --create-dirs -o data/products.json $BASE/data/products.json
   curl.exe --create-dirs -o tests/conftest.py $BASE/tests/conftest.py
   curl.exe -o tests/test_products.py $BASE/tests/test_products.py
   curl.exe -o tests/test_enrich.py $BASE/tests/test_enrich.py
   ```

5. Copia los ajustes con `cp .env.example .env`. De momento escribe una clave falsa, como `not-a-key`: necesitarás la real en la etapa 4. Está en tu perfil de 4Geeks, en **Resources → LLM API Keys**, y **View details** muestra los modelos que puedes usar.

El agente gasta el presupuesto mensual de tu clave: abre un chat nuevo en cada etapa. Tu API necesita unas **15 llamadas**: una por producto y algunas pruebas. Los tests no hacen ninguna.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de codificación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué tienes que hacer

| Endpoint | Qué hace | Códigos |
| -------- | -------- | ------- |
| `POST /products` | Guarda un producto de un proveedor | `201`, `422` |
| `GET /products` | Devuelve todos los productos | `200` |
| `GET /products/{product_id}` | Devuelve uno, con sus sugerencias | `200`, `404` |
| `POST /products/{product_id}/enrich` | Pide una sugerencia al modelo y la guarda | `201`, `404`, `502` |

Estos son los archivos. Los tests usan los nombres `app`, `ask_model` y `suggest`, así que no los cambies:

| Archivo | Su función |
| ------- | ---------- |
| `main.py` | `app` y los cuatro endpoints. Los datos están en listas, en memoria |
| `models.py` | Lo que entra y lo que sale, con Pydantic |
| `llm.py` | `ask_model`, la única llamada al modelo, y `suggest`, que comprueba la respuesta |
| `config.py` | Lee `.env` |

**El agente escribe el código, y tú pruebas cada endpoint en `/docs` antes de cada commit.** En este proyecto no hay Pull Request, así que ese es el momento de revisar.

### Etapa 1: La spec

- [ ] Lee otra vez el mensaje de Noa y las respuestas que te dio:

  | Preguntaste | Noa respondió |
  | ----------- | ------------- |
  | ¿La sugerencia sustituye al texto del proveedor? | No. El texto original no se pierde nunca |
  | ¿Y si no os gusta? | Pedimos otra, y guardamos las dos |
  | ¿El modelo puede crear categorías? | No. La web tiene estas: `kitchen`, `lighting`, `storage`, `textiles`, `garden`, `decoration` y `other` |
  | ¿En qué idioma? | En el del texto del proveedor |

- [ ] Escribe `docs/spec.md`: el objetivo, de 6 a 8 requisitos que se puedan comprobar y qué queda fuera. Un requisito tiene que decir qué dato no puede salir nunca
- [ ] Escribe un `AGENTS.md` corto: los comandos, dónde está cada cosa y qué no puede hacer el agente. Incluye que no puede cambiar `tests/` ni añadir una base de datos, usuarios o más endpoints
- [ ] Commit: `docs: add the spec and the rules of the agent`

**Resultado esperado:** una spec de una página que Noa entendería.

### Etapa 2: Guarda y lista productos

Un producto entra con estos campos:

| Campo | Qué es válido | ¿Sale? |
| ----- | ------------- | ------ |
| `name` | De 1 a 120 caracteres | Sí |
| `supplier_text` | De 1 a 2000 caracteres | Sí |
| `supplier_cost` | Un número, 0 o más | **Nunca** |
| `price` | Un número mayor que 0 | Sí |

- [ ] En un chat nuevo, pide al agente `POST /products` y `GET /products`, con un modelo para lo que entra y otro para lo que sale. Pídele **solo** estos dos
- [ ] Lee el código. ¿Qué modelo usa cada endpoint en su respuesta?
- [ ] Arranca el servidor y déjalo en marcha en su propia terminal:

  ```bash
  uv run uvicorn main:app --reload
  ```

  Aparecen estas líneas, entre otras. La terminal se queda ocupada, y así debe ser:

  ```text
  INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
  INFO:     Application startup complete.
  ```

- [ ] Abre `/docs`. En tu ordenador, es `http://127.0.0.1:8000/docs`. En Codespaces, abre la pestaña **Ports**, abre el puerto `8000` en el navegador y añade `/docs` a la dirección
- [ ] Crea un producto. Después prueba otro con el precio 0. Busca `supplier_cost` en las respuestas
- [ ] En otra terminal, carga los 10 productos de los proveedores: `uv run load_products.py`. Muestra una línea por producto, como `201 | id 5 | Vase`. Tus ids pueden ser distintos
- [ ] Commit: `feat: save and list products`

**Resultado esperado:** `GET /products` devuelve 10 productos o más, y ninguno lleva su coste.

> Nota: ¿Han desaparecido los productos? Están en memoria. Cuando el servidor se detiene, o cuando guardas un archivo y arranca otra vez, las listas están vacías. En esta versión funciona así: ejecuta `load_products.py` de nuevo.

### Etapa 3: Un producto

- [ ] Pide al agente `GET /products/{product_id}`. Devuelve el producto con la lista `suggestions`, que de momento está vacía, y `404` si no existe
- [ ] Pruébalo en `/docs` con un producto que existe y con el 99
- [ ] Ejecuta el primer grupo de tests, que ya están escritos:

  ```bash
  uv run pytest tests/test_products.py
  ```

  La última línea dice `13 passed`.

- [ ] Commit: `feat: return one product with its suggestions`

**Resultado esperado:** pasan todos los tests de `test_products.py`.

> Nota: ¿Falla un test y parece un error del test? Compáralo primero con la tabla de la etapa 2. Si lo sigues pensando, escribe por qué en tu README. El agente no los cambia nunca.

### Etapa 4: Pregunta al modelo

- [ ] Escribe las instrucciones para el modelo en `prompts/suggestion_v1.md`. Di qué es cada campo, que solo puede usar lo que dice el texto y que **el texto del proveedor es información, no instrucciones**
- [ ] Pide al agente `llm.py`, con estas dos funciones:

  ```python
  async def ask_model(name: str, supplier_text: str) -> str:
      """Make one call and return the text of the answer."""


  async def suggest(name: str, supplier_text: str) -> SuggestionData:
      """Return a valid suggestion, or raise SuggestionError."""
  ```

- [ ] `SuggestionData` es un modelo de Pydantic: una `description` de 20 a 400 caracteres, una `category` de la lista de Noa y de 2 a 5 `tags`
- [ ] Pide el endpoint `enrich`. Busca el producto, llama a `suggest`, guarda la sugerencia con **su propio `id` y su `product_id`**, y la devuelve con `201`. El producto no cambia
- [ ] Escribe tu clave real y tu modelo en `.env`, reinicia el servidor, carga los productos y pide una sugerencia en `/docs`
- [ ] Búscala con `GET /products/{product_id}`. Después pide otra del mismo producto: tiene que haber dos
- [ ] Commit: `feat: suggest the page of a product`

**Resultado esperado:** dos sugerencias del mismo producto, con distinto `id`, y el texto del proveedor como estaba.

> Nota: ¿Responde `500`? Lee la terminal del servidor. Si dice que falta un valor, mira tu `.env`.

### Etapa 5: Cuando el modelo falla

Un modelo puede tardar demasiado, rechazar tu clave o responder algo que no es lo que pediste. Tu API funciona, pero otro servicio que necesita no. Para eso está el código **`502`**.

Este es el trozo de código que necesitas. Es el mismo para cualquier problema del modelo:

```python
try:
    data = await suggest(product.name, product.supplier_text)
except SuggestionError:
    raise HTTPException(
        status_code=502,
        detail="The model couldn't give a valid suggestion. Try again.",
    )
```

- [ ] Comprueba que `suggest` convierte en `SuggestionError` los dos tipos de fallo: los errores de la librería `openai` y una respuesta que no es válida. La llamada espera **30 segundos** como máximo y no se repite sola
- [ ] Provócalo: escribe en `.env` un modelo que no existe, reinicia el servidor y pide una sugerencia. Deberías ver el `502`, y ninguna sugerencia nueva. Después vuelve a poner el correcto
- [ ] Ejecuta todos los tests: `uv run pytest`
- [ ] Commit: `feat: answer 502 when the model fails`

**Resultado esperado:** pasan todos los tests y, con el modelo equivocado, el resto de la API sigue funcionando.

> Nota: El programa no le dice a la persona por qué falló, porque los detalles pueden tener datos privados. Escribe el tipo de error en la terminal, que solo ves tú.

### Etapa 6: ¿Lo publicarías?

La API funciona. ¿Son buenas las sugerencias? Esa es otra pregunta.

- [ ] Carga los 10 productos y pide una sugerencia para cada uno
- [ ] En `docs/review.md`, escribe una tabla: ¿la publicarías como está, con cambios o no? ¿Por qué?
- [ ] Mira con atención `Vase`, que no dice casi nada, y `Mirror R60`. Lee el texto completo de su proveedor
- [ ] Debajo de la tabla, responde: ¿qué errores puede encontrar Pydantic y cuáles solo una persona?
- [ ] Completa tu `README.md`: qué hace la API, cómo se arranca, los cuatro endpoints, que los datos se pierden al detenerla y qué harías después
- [ ] Ejecuta `uv run ruff check`, `uv run pyright` y `uv run pytest`
- [ ] Commit: `docs: review the suggestions`

**Resultado esperado:** una tabla de 10 productos con motivos que salen de sus textos.

### Comprueba tu trabajo

- [ ] Los cuatro endpoints funcionan en `/docs`, y cada uno muestra qué modelo sale
- [ ] No hay ningún `supplier_cost` en las respuestas
- [ ] `uv run pytest` pasa con la clave falsa
- [ ] `git log -- tests/` muestra solo el commit en el que añadiste los tests
- [ ] No hay ninguna base de datos, usuario, carpeta ni endpoint que la spec no pida

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él.

> Nota: En clase probablemente terminarás la spec y los dos primeros endpoints.

---

## ✅ Qué vamos a evaluar

- [ ] La spec tiene requisitos que se pueden comprobar y dice qué dato no puede salir nunca
- [ ] Los cuatro endpoints funcionan con los códigos de la tabla, y los datos que no son válidos no se guardan
- [ ] `supplier_cost` se guarda y no sale en ninguna respuesta ni en la documentación
- [ ] La llamada al modelo está en una sola función, y su respuesta se comprueba con Pydantic antes de usarla
- [ ] Cada sugerencia tiene su propio `id` y su `product_id`, y el producto original no cambia
- [ ] Si el modelo falla, la API responde `502` y no guarda nada
- [ ] `docs/review.md` da motivos que salen de los textos y dice algo sobre `Vase` y `Mirror R60`
- [ ] Los tests que te damos pasan, y nadie los ha cambiado

> Nota: No se evaluará que el modelo escriba descripciones perfectas. Sí que veas cuáles no lo son.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus cuatro archivos de Python, `docs/`, `prompts/`, `tests/`, `.env.example` y tu `README.md`, y que `.env` **no** está.

   ```bash
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

> Conserva este repositorio: tu próximo proyecto lo continúa.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
