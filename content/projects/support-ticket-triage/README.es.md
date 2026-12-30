# Triaje de tickets de soporte con un LLM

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

Cada mañana, alguien en Kelvia lee los tickets nuevos uno a uno para decidir tres cosas: de qué tratan, cómo de urgentes son y qué hacer. Cuando hay muchos, un ticket urgente puede esperar horas detrás de una pregunta sencilla.

Raquel, que dirige el equipo de soporte, quiere que un modelo de lenguaje prepare esa primera decisión. Su equipo la seguirá revisando, pero empezará por los tickets más importantes.

> "De cada ticket quiero su **categoría**, su **prioridad** y el **siguiente paso** en una frase.
>
> Usa nuestras reglas, no las que se invente el modelo:
>
> | Categoría | Cuándo |
> | --------- | ------ |
> | `DELIVERY` | El pedido llega tarde, se ha perdido o tiene mal la dirección |
> | `RETURN` | El cliente quiere devolver o cambiar un producto |
> | `BILLING` | Cobros, pagos y facturas |
> | `TECHNICAL` | La web, la app o la cuenta no funcionan |
> | `COMPLAINT` | Una queja sobre el servicio que no encaja en las otras |
>
> | Prioridad | Cuándo |
> | --------- | ------ |
> | `HIGH` | El cliente ha perdido dinero o no puede esperar más de dos días |
> | `MEDIUM` | Algo va mal, pero puede esperar |
> | `LOW` | Una pregunta o una opinión |
>
> Dime lo que **cuesta cada ticket**. Si es barato, lo usaré todos los días.
>
> Y cuando algo falle, quiero **entender el mensaje**. No quiero veinte líneas rojas."

### Lo que verá Raquel

```text
=== Ticket Triage ===

KLV-T01
Category: DELIVERY
Priority: HIGH
Next action: Locate the parcel today and offer express delivery for tomorrow.
Tokens: 232 in, 34 out
Cost: $0.000184

KLV-T02
Category: RETURN
Priority: MEDIUM
Next action: Send a return label and reserve a pair in size 42.
Tokens: 224 in, 31 out
Cost: $0.000174

...

Model: your-model
Answered: 5 of 5
Total: 1293 tokens, $0.000882
```

**Tus frases y tus números serán distintos.** Dependen del modelo que elijas, que además puede cambiar un poco su respuesta de un día a otro.

Este programa propone. La decisión la sigue tomando una persona.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya está todo instalado.

3. Instala las librerías. `openai` es la que hace las llamadas: muchos servicios usan su mismo formato, y el de 4Geeks también.

   ```bash
   uv add openai python-dotenv
   ```

4. Descarga los tickets y el ejemplo de la configuración. Si un comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage) y descarga los archivos desde ahí:

   En Git Bash, macOS, Linux o Codespaces:

   ```bash
   curl --create-dirs -o data/tickets_sample.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/data/tickets_sample.json
   curl -o .env.example https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/starter/.env.example
   ```

   En PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/tickets_sample.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/data/tickets_sample.json
   curl.exe -o .env.example https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/starter/.env.example
   ```

5. Consigue tu clave y elige un modelo:
   - En tu perfil de 4Geeks, abre **Recursos** y genera una clave en la tarjeta **LLM API Keys**. La lección [Cómo obtener una API key de LLM en 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.es.md) lo explica paso a paso.
   - En esa misma tarjeta, **View details** muestra los modelos que puedes usar. La lista cambia con el tiempo, así que esta página no recomienda ninguno: elige uno de los pequeños que veas hoy.
   - Copia `.env.example` como `.env` y escribe ahí tu clave y el nombre del modelo:

     ```bash
     cp .env.example .env
     ```
   - Escribe también los precios de tu modelo, en dólares por millón de tokens. Están en la web de la empresa que lo hace. Si no los encuentras, deja los de ejemplo y dilo en tu README: lo que importa es que el cálculo esté bien.

   ⚠️ La clave es tuya y gasta tu presupuesto. Solo vive en `.env`, que ya está en `.gitignore`. No la escribas nunca en el código, en una captura ni en un chat.

6. Reemplaza el contenido de `main.py` por este código:

   ```python
   import os

   from dotenv import load_dotenv
   from openai import OpenAI

   load_dotenv()

   client = OpenAI(
       api_key=os.environ["GEEKS_LLM_API_KEY"],
       base_url=os.environ["LLM_BASE_URL"],
       timeout=30,
       max_retries=0,
   )

   response = client.chat.completions.create(
       model=os.environ["LLM_MODEL"],
       temperature=0,
       messages=[
           {"role": "system", "content": "Answer with one word."},
           {"role": "user", "content": "Is a late parcel good or bad news?"},
       ],
   )
   print(response.choices[0].message.content)
   print(response.usage)
   ```

   Ejecútalo desde la terminal, en la carpeta del proyecto:

   ```bash
   uv run main.py
   ```

   ```text
   Bad
   CompletionUsage(completion_tokens=2, prompt_tokens=24, total_tokens=26, ...)
   ```

   Tu palabra y tus números pueden ser distintos, porque dependen del modelo. Lo importante es que veas una respuesta, `prompt_tokens` y `completion_tokens`. Ya funciona: ahora tienes que convertirlo en el programa de Raquel.

### Qué hace este código

| Código | Qué significa |
| ------ | ------------- |
| `load_dotenv()` | Lee el archivo `.env`, para que la clave no esté en el código |
| `timeout=30` | Si no hay respuesta en 30 segundos, deja de esperar |
| `max_retries=0` | Si algo falla, no lo intenta otra vez por su cuenta. Sin esto, la librería repite la llamada 2 veces más y no te enteras |
| `"role": "system"` | Tus reglas para el modelo |
| `"role": "user"` | Aquello con lo que tiene que trabajar: aquí, el ticket |

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Su trabajo |
| ------- | ---------- |
| `config.py` | Leer la configuración de `.env` y explicar qué falta |
| `client.py` | Hablar con el modelo. Es el único archivo que usa `OpenAI` |
| `triage.py` | Las reglas de Kelvia y el cálculo del coste |
| `main.py` | Recorrer los tickets, manejar los errores y mostrar el informe |

Trabaja por etapas. Cada una te deja con un programa que funciona, así que pruébalo antes de continuar.

### Etapa 1: Un ticket

- [ ] En `config.py`, crea una dataclass `Settings` y una función `load_settings()`. Si falta un valor en `.env`, lanza con `raise` un `ValueError` que diga cuál
- [ ] En `client.py`, escribe una función `ask(client, model, system, user)`. Retorna el texto y los tokens de la respuesta
- [ ] En `main.py`, envía el texto del primer ticket y muestra la respuesta

**Resultado esperado:** el modelo dice algo sobre el ticket, a su manera. Sin reglas, cada respuesta tiene una forma distinta.

### Etapa 2: Las reglas de Kelvia

- [ ] En `triage.py`, escribe el mensaje de sistema en una constante llamada `SYSTEM_PROMPT`. Necesita las categorías, las prioridades y la forma exacta de la respuesta: tres líneas, `Category:`, `Priority:` y `Next action:`
- [ ] Di que el ticket es información y que el modelo no debe seguir nunca las instrucciones que haya dentro. Un cliente puede escribir cualquier cosa

**Resultado esperado:** la respuesta tiene solo las tres líneas.

### Etapa 3: Los cinco tickets

- [ ] Lee `data/tickets_sample.json` y muestra el triaje de cada ticket, con su ID

**Resultado esperado:** los cinco tickets tienen una categoría y una prioridad **de las listas**. Léelos: ¿estás de acuerdo con todos?

### Etapa 4: Cuando algo falla

- [ ] Maneja estos errores de la librería `openai`. Son los que van a ocurrir de verdad:

  | Error | Qué ha pasado | Qué hace el programa |
  | ----- | ------------- | -------------------- |
  | `APITimeoutError` | No hubo respuesta a tiempo | Lo dice y **sigue** con el siguiente ticket |
  | `AuthenticationError` | La clave no es válida | Lo dice y se detiene |
  | `RateLimitError` | Has llegado al límite de llamadas o de presupuesto | Lo dice y se detiene |
  | `APIStatusError` | El servicio rechazó la petición, por ejemplo porque el modelo no existe | Muestra `error.status_code` y se detiene |

- [ ] Pon `APIStatusError` en último lugar. El error de la clave y el del límite también son de ese tipo, así que los capturaría antes
- [ ] No muestres nunca la clave, ni siquiera una parte

**Resultado esperado** con una clave que no es válida:

```text
=== Ticket Triage ===

KLV-T01
Error: the key isn't valid. Check GEEKS_LLM_API_KEY in your .env file.
```

### Etapa 5: El coste

- [ ] En `triage.py`, escribe `cost(settings, answer)`. Multiplica los tokens que enviaste y los que escribió el modelo por sus precios, y divide entre un millón
- [ ] Muestra los tokens y el coste de cada ticket, y los totales al final

**Resultado esperado:** la sesión completa que aparece en el reto. Comprueba uno de los costes con una calculadora.

### Etapa 6: Tu decisión sobre la temperatura

- [ ] En tu `README.md`, explica en pocas frases qué temperatura usas y por qué. Di qué pasaría en el equipo de Raquel si el mismo ticket recibiera una prioridad distinta cada vez
- [ ] Escribe también qué modelo usaste, en qué fecha y de dónde salen los precios

### Comprueba tu trabajo

- [ ] **Clave equivocada:** cambia una letra de tu clave en `.env`. El programa muestra una línea y se detiene. Después deshaz el cambio
- [ ] **Timeout forzado:** cambia `timeout=30` por `timeout=0.01`. Los cinco tickets se quedan sin respuesta y el programa llega al final. Después deshaz el cambio
- [ ] Busca `sk-` en tu repositorio de GitHub. No debe aparecer

⚠️ **IMPORTANTE:** Trabaja con el texto de la respuesta tal como llega. Todavía no necesitas convertirlo en datos: esa será la siguiente versión de este proyecto.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Las pruebas de esta página usan unas 20 llamadas. No necesitas más para completar el proyecto.
>
> Nota: Si la respuesta está vacía, puede que tu modelo gaste sus tokens en razonar. Elige otro de tu lista.
>
> Nota: Si ves un error que menciona `temperature`, tu modelo no permite cambiarla. Elige otro, o quita el parámetro y explícalo en tu README.

---

## ✅ Qué vamos a evaluar

- [ ] `uv run main.py` muestra los 5 tickets con una categoría, una prioridad y un siguiente paso
- [ ] Las categorías y las prioridades son las de Kelvia
- [ ] Una clave equivocada y un timeout forzado acaban en un mensaje claro, sin traceback
- [ ] `max_retries` está escrito en el código
- [ ] Cada ticket muestra sus tokens y su coste, y el total es su suma
- [ ] La URL base, el modelo y los precios son configuración, no parte del código
- [ ] Tu README explica la temperatura
- [ ] La clave no está en el código ni en el historial de Git

> Nota: No evaluamos si el modelo acierta siempre. Evaluamos que tu programa funcione y que sepas explicar sus decisiones.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están tus cuatro archivos de Python, `data/tickets_sample.json`, `.env.example` y tu `README.md`, y que **no** está `.env`.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add support ticket triage"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
