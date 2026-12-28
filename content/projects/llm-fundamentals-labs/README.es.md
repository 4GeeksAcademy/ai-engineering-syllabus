# Laboratorios de fundamentos de LLM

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

Vas a poner un modelo de lenguaje dentro de un programa. Antes de hacerlo, necesitas responder a unas preguntas que parecen fáciles:

- ¿Cuánto cuesta una llamada?
- ¿Por qué responde algo distinto cada vez?
- ¿Por qué ha olvidado lo que le dije al principio?
- ¿Cómo puede una respuesta estar tan bien escrita y ser falsa?

Aquí no vas a leer las respuestas. Vas a hacer **seis laboratorios pequeños** y a medirlas tú.

Todos funcionan igual: **primero escribes tu predicción, después ejecutas el código y después comparas.** Una predicción equivocada es el resultado más útil, porque te enseña algo que creías y no era verdad.

| Laboratorio | Pregunta | Llamadas al modelo |
| ----------- | -------- | ------------------ |
| 1. Tokens | ¿Qué cuenta el modelo, si no cuenta palabras? | 2 |
| 2. Temperatura | ¿Cuánto cambia la respuesta si repito la pregunta? | 10 |
| 3. Presupuesto de contexto | ¿Qué se pierde en una conversación larga? | 0 |
| 4. Coste | ¿Cuánto vale una llamada y cuánto un mes? | 0 |
| 5. Fallos | ¿Qué tipos de respuestas malas hay? | 0 |
| 6. ¿Qué modelo? | ¿Necesito el más grande? | 0 |

Tienes **20 llamadas** para todo. Los laboratorios usan 12, y las otras 8 son para tus propios experimentos.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **GitHub Codespaces (recomendado):** pulsa _Code → Codespaces → Create codespace on main_. Ya está todo instalado.
   - **En tu ordenador:** [instala uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Instala las librerías:

   ```bash
   uv add openai tiktoken python-dotenv
   ```

4. Descarga el material. Si un comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/llm-fundamentals-labs/starter) y descarga los archivos desde ahí. `LABS.es.md` es el informe en español: si lo prefieres, descárgalo y guárdalo como `LABS.md`.

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/llm-fundamentals-labs/starter/{llm.py,LABS.md,.env.example}"
   curl --create-dirs -o "data/#1.json" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/llm-fundamentals-labs/starter/data/{conversation,prices,answers}.json"
   ```

   | Archivo | Qué es |
   | ------- | ------ |
   | `llm.py` | La función que pregunta al modelo. Ya está escrita: no la cambies |
   | `LABS.md` | Tu informe: predicciones, resultados y conclusiones |
   | `data/` | Los datos de los laboratorios 3, 4 y 5 |

5. Consigue tu clave y elige un modelo:
   - En tu perfil de 4Geeks, abre **Recursos** y genera una clave en la tarjeta **LLM API Keys**. La lección [Cómo obtener una API key de LLM en 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.es.md) lo explica paso a paso.
   - En esa misma tarjeta, **View details** muestra los modelos que puedes usar. La lista cambia con el tiempo, así que esta página no recomienda ninguno: elige uno de los pequeños que veas hoy.
   - Copia `.env.example` como `.env` y escribe ahí tu clave y el nombre del modelo:

     ```bash
     cp .env.example .env
     ```

   ⚠️ La clave es tuya y gasta tu presupuesto. Solo vive en `.env`, que ya está en `.gitignore`. No la escribas nunca en el código, en una captura ni en un chat.

6. Comprueba que todo funciona. Reemplaza el contenido de `main.py` por este y ejecútalo con `uv run main.py`. Usa una de tus 20 llamadas:

   ```python
   from llm import ask

   reply = ask("Say hello in three words.", lab="0")
   print(reply.text)
   print(reply.input_tokens, reply.output_tokens)
   ```

   Verás un saludo y dos números: los tokens que enviaste y los que escribió el modelo.

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Escribe cada laboratorio con código en su propio archivo. En todos, **completa tu predicción en `LABS.md` antes de ejecutar nada**.

### Laboratorio 1: Tokens

Un modelo no lee letras ni palabras. Lee **tokens**: trozos de texto que pueden ser una palabra, una parte de una palabra o un símbolo. Pagas por ellos y los límites se miden en ellos.

- [ ] En `lab1_tokens.py`, cuenta los caracteres, las palabras y los tokens de estos cuatro textos:

  ```python
  TEXTS = {
      "English": "The order arrived two days late and the box was open.",
      "Spanish": "El pedido llegó dos días tarde y la caja estaba abierta.",
      "Code": "for order in orders: print(order['id'], order['total'])",
      "Emojis": "📦😡 2 days late!!! 😭😭",
  }
  ```

- [ ] `tiktoken` cuenta los tokens en tu ordenador, sin llamar al modelo:

  ```python
  encoding = tiktoken.get_encoding("o200k_base")
  tokens = len(encoding.encode("Hello, world"))
  ```

- [ ] Pregunta al modelo dos veces, con el prompt `Answer only with the word ok.` seguido del texto en inglés y después del texto en español. Compara tu recuento local del **prompt completo** con `reply.input_tokens`

**Resultado esperado:** el texto con emojis mide menos de la mitad que los demás y no necesita menos tokens. Y los dos recuentos del mismo prompt **no** son iguales. Explica por qué en `LABS.md`.

> Nota: Cada familia de modelos divide el texto a su manera, y `o200k_base` es solo una de ellas. Además, el servicio añade unos tokens que no ves para separar los mensajes. Por eso el recuento local es una estimación, y el del servicio es el que pagas.
>
> Nota: La primera vez, `tiktoken` descarga su vocabulario. Necesitas Internet aunque no llames al modelo.

### Laboratorio 2: Temperatura

- [ ] En `lab2_temperature.py`, envía este prompt 5 veces con temperatura 0 y 5 veces con temperatura 1. Cuenta cuántas respuestas **distintas** hay en cada grupo:

  ```text
  Invent a name for a coffee shop that is run by cats. Answer only with the name.
  ```

- [ ] En `LABS.md`, escribe en qué tarea usarías cada temperatura y por qué

**Resultado esperado:** normalmente hay más respuestas distintas con 1 que con 0. Con 0 también puede haber más de una: reduce los cambios, pero no promete que desaparezcan.

> Nota: Si ves un error que menciona `temperature`, tu modelo no permite cambiarla. Elige otro de tu lista.

### Laboratorio 3: Presupuesto de contexto

Un modelo no recuerda nada. En cada llamada, el programa vuelve a enviar la conversación. Cuando ya no cabe, algo se tiene que quedar fuera.

- [ ] En `lab3_context.py`, lee `data/conversation.json`. Cada mensaje dice cuántos tokens tiene
- [ ] Escribe `fit(messages, budget)`. Conserva siempre el primer mensaje, el de `system`, y después los más recientes que quepan. Se detiene en el primero que no cabe y los retorna en su orden original
- [ ] Pruébala con 200 y con 400 tokens

**Resultado esperado:** con 400 tokens caben los 8 mensajes. Con 200 caben solo 4. Mira la última pregunta del cliente y en qué mensaje está la respuesta.

### Laboratorio 4: Coste

Un asistente recibe 800 preguntas al día, 30 días al mes. En cada llamada envía 600 tokens y el modelo escribe 150.

- [ ] En `lab4_cost.py`, escribe `call_cost(input_tokens, output_tokens, price)`. Los precios de `data/prices.json` están en dólares **por millón de tokens** y son inventados
- [ ] Muestra el coste de una llamada y de un mes con cada uno de los tres modelos

**Resultado esperado:** un mes con el modelo `Small` cuesta $2.88.

### Laboratorio 5: Fallos

`data/answers.json` tiene 12 respuestas que están mal. Lee cada una con su pregunta y sus datos, y ponle **una** de estas etiquetas:

| Etiqueta | Qué ocurre |
| -------- | ---------- |
| `hallucination` | Se inventa algo que no existe o que no está en el texto |
| `truncation` | La respuesta se corta antes de terminar |
| `refusal` | Se niega a responder algo razonable |
| `format drift` | El contenido es correcto, pero no respeta el formato que pediste |
| `stale knowledge` | Lo que dice era verdad, pero ha cambiado |
| `reasoning error` | Tiene los datos correctos y llega a una conclusión equivocada |

- [ ] Escribe las 12 etiquetas en `LABS.md`, exactamente como están en la tabla, con un motivo en pocas palabras

**Resultado esperado:** cada etiqueta aparece dos veces. Apréndelas bien: usarás las mismas para medir tus propios programas.

### Laboratorio 6: ¿Qué modelo?

Hay cuatro opciones. La más barata es la primera:

| Opción | Cuándo sirve |
| ------ | ------------ |
| Sin modelo | Hay una regla exacta. El código normal es más rápido, es gratis y nunca se inventa nada |
| Modelo pequeño | Tareas cortas y sencillas, muchas veces o con poca espera |
| Modelo grande | Textos largos, matices o tareas donde importa la calidad de la escritura |
| Modelo de razonamiento | Problemas de varios pasos que dependen unos de otros. Es más lento y también cobra por lo que piensa |

- [ ] Elige una opción para cada caso y explícala en una frase en `LABS.md`:

  | Caso | Tarea |
  | ---- | ----- |
  | A | Añadir los impuestos a 5.000 precios |
  | B | Decir si cada una de 20.000 reseñas cortas al día es positiva o negativa |
  | C | Escribir una propuesta para un cliente importante a partir de un documento de 10 páginas |
  | D | Organizar los turnos de 30 personas con 12 restricciones y explicar cada decisión |
  | E | Comprobar que un correo tiene una `@` |
  | F | Detectar el idioma de cada mensaje de un chat, sin hacer esperar al cliente |

### Tu nota

- [ ] Al final de `LABS.md`, escribe media página: qué predicción fue la más equivocada, qué aprendiste de ella y qué comprobarás antes de fiarte de una respuesta

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora. La función que llama al modelo ya está escrita: aquí no se evalúa cómo te conectas, sino lo que entiendes de sus respuestas.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: ¿Has repetido una llamada por error? El log también la cuenta. Si llegas a 20, usa los resultados que están en `logs/calls.jsonl`.

---

## ✅ Qué vamos a evaluar

- [ ] `LABS.md` está completo, con una predicción en los laboratorios 1 a 4
- [ ] Los archivos de los laboratorios 1 a 4 funcionan con `uv run` y sus resultados coinciden con los de `LABS.md`
- [ ] `fit` retorna 4 mensajes con 200 tokens y 8 con 400
- [ ] Las 12 etiquetas usan los nombres exactos de la tabla
- [ ] Cada elección del laboratorio 6 tiene un motivo
- [ ] `logs/calls.jsonl` tiene entre 10 y 20 llamadas
- [ ] La clave no está en el repositorio

> Nota: Una predicción equivocada no baja tu evaluación. Una predicción cambiada después de ver el resultado no te enseña nada.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están `LABS.md`, tus cuatro laboratorios y `logs/calls.jsonl`, y que **no** está `.env`.

   ```bash
   git add .
   git commit -m "Complete the LLM labs"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el botón del **avión de papel**, en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
