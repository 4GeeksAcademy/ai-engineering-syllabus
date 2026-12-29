# Reglas que salen del código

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

**Ruta Norte** es una biblioteca de bicicletas: cada persona socia se lleva una durante una semana y después la devuelve. Su programa lo escriben personas voluntarias y, desde el mes pasado, las ayuda un agente de programación.

Un agente empieza cada conversación sin saber nada del proyecto. Por eso existe un archivo llamado `AGENTS.md`, que el agente lee antes de trabajar. Cada vez que el agente hacía algo raro, alguien añadía una regla. Ahora hay **40**, y Vera, que coordina al voluntariado, tiene un problema:

> "La regla 3 dice que los precios van en céntimos. La 8 dice que van en euros. Hay una que le pide al agente que llame Capitán a alguien. ¡Y el agente sigue haciendo cosas que no queremos!
>
> No necesito más reglas. Necesito **unas pocas que sean verdad y que pueda comprobar**. Si llega un cambio, quiero leer la regla, mirar el cambio y decir: se cumple o no se cumple."

### La regla que quiere Vera

| | Regla | ¿Se puede comprobar? |
| --- | --- | --- |
| ❌ | Escribe código limpio | No. Cada persona entiende algo distinto |
| ❌ | Maneja bien las fechas | No. ¿Qué es "bien"? |
| ✅ | Los préstamos reciben la fecha como `today`. Nunca llaman a `date.today()` | Sí. Buscas `date.today()` en el cambio |

Las del segundo tipo no salen de tu imaginación. Salen de **leer el código**: algo que el proyecto ya hace bien y debe continuar, o algo que hace mal y no debe repetirse.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **GitHub Codespaces (recomendado):** pulsa _Code → Codespaces → Create codespace on main_.
   - **En tu ordenador:** clónalo y abre la carpeta en tu editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Descarga el programa de Ruta Norte. Si un comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/rules-from-code/starter) y descarga los archivos desde ahí:

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/{main.py,models.py,storage.py,loans.py,prices.py,messages.py,report.py,AGENTS.md,change.diff}"
   curl --create-dirs -o "data/#1.json" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/data/{bikes,loans}.json"
   curl --create-dirs -o "tests/test_loans.py" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/tests/test_loans.py"
   ```

4. Comprueba que todo funciona. La fecha la escribes tú, así todo el mundo ve el mismo resultado:

   ```bash
   uv add --dev pytest
   uv run main.py 2027-03-15
   uv run python -m pytest
   ```

   ```text
   === Ruta Norte, 2027-03-15 ===
   RN-01 | City | AVAILABLE | 31.50 EUR a week
   ...
   Loans this month: 0
   ```

   Los 4 tests pasan.

5. Haz un primer commit con el programa tal como lo recibiste:

   ```bash
   git add .
   git commit -m "chore: add the Ruta Norte program"
   ```

Usarás el agente de tu editor: Copilot en VS Code o Cursor (ahora se llama Grok Build).

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Entregarás dos archivos: `AGENTS.md`, con las reglas nuevas, y `REPORT.md`, con los motivos. **No cambies el código de Python**: si ves algo malo, escribe una regla para que no vuelva a ocurrir.

### Etapa 1: Lee antes de preguntar

- [ ] Lee los 7 módulos y el test. Son cortos: unas 200 líneas en total
- [ ] En `REPORT.md`, escribe una tabla con al menos **4 buenas prácticas** y **4 malas**. Cada una lleva su archivo y su línea

  | Buena o mala | Qué hace | Dónde |
  | ------------ | -------- | ----- |
  | Buena | Los préstamos reciben la fecha, así los tests pueden elegirla | `loans.py`, `days_late` |

- [ ] Cuando tengas tu lista, pide al agente la suya: `Lee los archivos de Python. Haz una lista de las prácticas que una persona nueva debería copiar y de las que no. Dame el archivo y la línea de cada una. No cambies nada.`
- [ ] Abre cada sitio que mencione. Añade a tu tabla lo que sea verdad, y escribe una cosa que dijo el agente y que no aceptaste, con el motivo

**Resultado esperado:** una tabla en la que cada fila se puede comprobar en menos de un minuto.

> Nota: ¿Por dónde empezar? En `data/loans.json` hay 3 préstamos de marzo, pero el programa dice `Loans this month: 0`. No aparece ningún error. ¿Por qué?

### Etapa 2: Ocho reglas

- [ ] Convierte tu tabla en **8 reglas**: al menos 3 que protejan algo bueno y al menos 3 que eviten repetir algo malo. La de `today` es el ejemplo, así que no cuenta
- [ ] Para cada una, escribe en `REPORT.md` de dónde sale y qué tiene que buscar una persona en un cambio

  | Regla | Sale de | Qué buscar |
  | ----- | ------- | ---------- |
  | Los préstamos reciben la fecha como `today`. Nunca llaman a `date.today()` | `loans.py`, `days_late` | `date.today()` en una línea que empieza por `+` |

- [ ] Vuelve a leer cada regla con esta lista. Si una respuesta es "no", reescríbela. Los ejemplos son de otro programa, uno de recetas:

  | Pregunta | ❌ | ✅ |
  | -------- | --- | --- |
  | ¿Dos personas pueden llegar a la misma respuesta? | Usa buenos nombres | Los nombres de las funciones que guardan algo empiezan por `save_` |
  | ¿Nombra algo del proyecto? | Organiza bien los archivos | Las recetas solo se leen en `recipes.py` |
  | ¿Dice qué hacer, y no solo qué evitar? | No escribas recetas largas | Una receta tiene 10 pasos como máximo |
  | ¿Tiene que comprobarlo una persona? | Ordena los imports: lo hace una herramienta | El nombre de quien cocina nunca aparece en una receta |

**Resultado esperado:** 8 reglas, y cada una cabe en una o dos frases.

### Etapa 3: De 40 a 12

- [ ] Lee las 40 reglas de `AGENTS.md`. En `REPORT.md`, escribe el número de cada regla que quites junto a su motivo:

  | Motivo | Qué significa |
  | ------ | ------------- |
  | Repetida | Otra regla ya lo dice |
  | Vaga | Dos personas entenderían cosas distintas |
  | Personal | Es el gusto de una persona, no una necesidad del proyecto |
  | Contradictoria | Dice lo contrario que otra |
  | Falsa | Habla de algo que no existe en el proyecto |
  | Lo hace una herramienta | `ruff` lo encuentra mejor que una persona |
  | Lo sabe todo el mundo | El agente no necesita que se lo digas |

- [ ] Hay dos pares de reglas que se contradicen. Vera ya ha encontrado uno: encuentra el otro. Resuelve los dos con el código, no con tu gusto, y escribe qué archivo te da la razón
- [ ] Escribe el `AGENTS.md` nuevo: qué es el proyecto en dos frases, cómo se ejecuta y se prueba, y **12 reglas como máximo**, con las tuyas y las que han sobrevivido

**Resultado esperado:** un `AGENTS.md` que se lee en un minuto.

### Etapa 4: Se cumple o no se cumple

`change.diff` es un cambio que un agente preparó para Ruta Norte. Las líneas que empiezan por `+` son nuevas. Parece bueno, y su test pasa.

- [ ] Da tu `AGENTS.md` y `change.diff` a otra persona. No le expliques nada
- [ ] Para cada regla, esa persona escribe `se cumple`, `no se cumple` o `no se aplica`, y la línea que lo demuestra. Añade su tabla a `REPORT.md`, con su nombre o su usuario de GitHub si está de acuerdo
- [ ] Si duda, o si no estáis de acuerdo, **el problema es la regla**. Reescríbela, y anota cómo era antes y cómo es ahora

**Resultado esperado:** al menos dos reglas que `change.diff` no cumple, y ninguna regla con la respuesta "depende".

### Etapa 5: El agente con tus reglas

- [ ] Abre un chat **nuevo**, para que el agente lea el archivo nuevo, y pídele: `Añade una función que cuente las bicicletas que están en reparación y muestra el número en main.py`
- [ ] Antes de aceptarlo, lee el cambio con `git diff` y repasa tus 12 reglas. Escribe en `REPORT.md` cuáles cumplió y cuáles no
- [ ] Si no cumplió alguna, mejora la regla e inténtalo otra vez, **solo una**. Después vuelve al código original con `git restore "*.py"`

**Resultado esperado:** tu informe muestra lo que consiguieron tus reglas y también lo que no. Una regla ayuda al agente, pero no lo obliga.

⚠️ **IMPORTANTE:** El agente puede proponer y escribir. Tú decides, lees cada cambio, lo compruebas y respondes por él.

> Nota: En clase probablemente terminarás las etapas 1 y 2. La revisión de la etapa 4 necesita a otra persona: acuerda una hora con alguien de tu clase.
>
> Nota: Este proyecto usa pocas llamadas. Empieza un chat nuevo en cada etapa: en un chat largo, el agente envía otra vez toda la conversación con cada mensaje, y cuesta más.

---

## ✅ Qué vamos a evaluar

- [ ] `REPORT.md` tiene al menos 4 buenas prácticas y 4 malas, y todas existen en el archivo que dice
- [ ] Las 8 reglas hablan de este proyecto, y cada una se puede responder con `se cumple` o `no se cumple` delante de un cambio
- [ ] `AGENTS.md` tiene 12 reglas como máximo, y ninguna es repetida, vaga, personal ni contradictoria
- [ ] Las dos contradicciones se resuelven con un archivo del proyecto como prueba
- [ ] Otra persona aplicó las reglas a `change.diff`, y las dudas terminaron en una regla mejor
- [ ] El código de Python es el mismo que al principio

> Nota: Tus reglas no tienen que ser iguales que las de otra persona. Tienen que ser verdad, y se tienen que poder comprobar.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están `AGENTS.md` y `REPORT.md`.
2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el botón del **avión de papel**, en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
