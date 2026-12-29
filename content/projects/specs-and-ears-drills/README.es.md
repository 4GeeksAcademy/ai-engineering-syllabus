# Ejercicios de specs y EARS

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

**Lince** es un grupo de clínicas veterinarias pequeñas. Su recepción recibe 80 llamadas al día, y un agente va a construir un programa para reservar citas. Abril, de la recepción, escribió lo que necesitan:

> "La confirmación debería llegar rápido. Y avisad a la gente antes de su cita, que se le olvida."

El agente hizo exactamente eso. La confirmación llegó en 4 minutos, y el recordatorio, diez minutos antes de la cita. ¿Está mal? Nadie puede decirlo: "rápido" y "antes" no tienen un número.

Un agente no pregunta mucho. Cuando falta algo, **decide por ti**, y te enteras cuando ya está hecho. En estos cinco ejercicios practicarás cómo decidirlo tú primero, por escrito.

| | Requisito | ¿Se puede comprobar? |
| --- | --- | --- |
| ❌ | La confirmación debería llegar rápido | No. ¿Para quién? ¿Cómo de rápido? |
| ✅ | Cuando una persona reserva una cita, el sistema debe enviar una confirmación en 1 minuto o menos | Sí. Con un reloj |

El segundo está escrito en **EARS**, una forma de escribir requisitos con cinco patrones:

| Patrón | Cuándo se usa | Cómo empieza |
| ------ | ------------- | ------------ |
| `siempre` | Es verdad siempre | **El** sistema **debe**... |
| `evento` | Ocurre algo | **Cuando** ..., el sistema **debe**... |
| `estado` | Mientras algo es verdad | **Mientras** ..., el sistema **debe**... |
| `no deseado` | Algo va mal | **Si** ..., **entonces** el sistema **debe**... |
| `opcional` | Solo algunos sitios lo tienen | **Donde** ..., el sistema **debe**... |

### Lo que verás al final

```text
$ uv run check.py
Drill 1: ok
Drill 2: ok
Drill 3: ok
Drill 4: ok
Drill 5: ok

This only checks the form. Another person has to say if it's good.
```

La última línea va en serio: esto solo comprueba la forma, y otra persona tiene que decir si está bien. `check.py` sabe si un requisito empieza por `Cuando`. No sabe si la idea es buena. Para eso necesitas a alguien de tu clase.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **GitHub Codespaces (recomendado):** pulsa _Code → Codespaces → Create codespace on main_.
   - **En tu ordenador:** clónalo y abre la carpeta en tu editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Descarga los ejercicios. Si un comando no funciona, abre la [carpeta del proyecto](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/specs-and-ears-drills/starter) y descarga los archivos desde ahí:

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/specs-and-ears-drills/starter/check.py"
   curl --create-dirs -o "drills/#1.md" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/specs-and-ears-drills/starter/es/{1-ears,2-scope,3-spec-plan-tasks,4-change,5-method}.md"
   ```

4. Comprueba que todo funciona. De momento, casi todo está `to fix`, es decir, por arreglar:

   ```bash
   uv run check.py
   ```

5. Haz un primer commit:

   ```bash
   git add .
   git commit -m "chore: add the drills"
   ```

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Escribe dentro de cada archivo de `drills/`. No cambies las tablas ni el formato de las líneas que empiezan por `- **R1**` o `- [ ] **T1**`, porque `check.py` las necesita. Puedes escribir en español o en inglés: también entiende `When ..., the system shall`.

Después de cada ejercicio, ejecuta `uv run check.py` y haz un commit.

### Ejercicio 1: De vago a EARS

- [ ] En `1-ears.md`, convierte 10 frases de la recepción en 10 requisitos, dos de cada patrón
- [ ] Decide los datos que faltan: un número, una hora, una persona
- [ ] Cada requisito tiene **un solo** `debe`. Si necesitas dos, son dos requisitos

**Resultado esperado:** `Drill 1: ok`, y ningún requisito con palabras como "rápido" o "fácil".

### Ejercicio 2: Qué queda fuera

- [ ] En `2-scope.md`, decide qué entra en una primera versión de dos semanas: `must`, `could` o `won't`
- [ ] Hay **4 musts como máximo**. Cada decisión tiene un motivo que habla del objetivo: menos llamadas

**Resultado esperado:** un alcance que puedes defender delante de quien propuso la idea que dejaste fuera.

> Nota: `won't` es la columna más útil. Un agente que no sabe qué queda fuera lo construirá, porque parece útil.

### Ejercicio 3: Spec, plan o tarea

- [ ] En la parte A de `3-spec-plan-tasks.md`, di si cada una de las 12 frases es `spec`, `plan` o `tarea`
- [ ] En la parte B, escribe entre 3 y 5 tareas para un requisito. Cada una cita su requisito y dice cómo se comprueba

**Resultado esperado:** tareas que podrías dar a un agente una a una, y saber si cada una está terminada.

### Ejercicio 4: El cambio

- [ ] En `4-change.md`, la spec está terminada y todas sus tareas están hechas. Entonces llega un mensaje con dos cambios
- [ ] Edita **primero la spec** y después las tareas: `[ ]` para las que se rehacen y para las nuevas, `[x]` para las que siguen igual
- [ ] Completa el registro: qué requisitos cambian, qué tareas se rehacen y por qué las demás no

**Resultado esperado:** la spec describe el sistema de hoy, no el de ayer. Si solo escribiste una tarea nueva al final, vuelve a leer R3 y R4.

### Ejercicio 5: ¿Qué método?

- [ ] En `5-method.md`, elige para 6 situaciones cómo empezarías: con una spec (**SDD**), con un objetivo que ya se puede comprobar (**GDD**) o con un número que quieres mejorar (**ODD**)

**Resultado esperado:** un método y un motivo para cada una.

> Nota: SDD es un nombre que encontrarás en muchos sitios. GDD y ODD no tienen una única definición: aquí usamos la de la tabla del ejercicio.

### La revisión

- [ ] Cuando `check.py` diga `ok` en los cinco ejercicios, intercambia tu repositorio con alguien de tu clase
- [ ] En un archivo llamado `REVIEW.md` de **tu** repositorio, esa persona responde con un ejemplo a cada pregunta:

  1. ¿Qué requisito podrían construir dos personas de dos formas distintas?
  2. ¿Qué requisito tiene un número que no se explica?
  3. ¿Qué `must` podría esperar? ¿Qué `won't` te sorprendió?
  4. ¿Qué tarea no podrías comprobar con lo que está escrito?
  5. Después del cambio, ¿hay algo en la spec que ya no es verdad?

- [ ] Mejora lo que encontró la revisión y escribe debajo de cada respuesta qué cambiaste. Si no estás de acuerdo, escribe por qué

**Resultado esperado:** al menos dos mejoras que `check.py` no te podía pedir.

⚠️ **IMPORTANTE:** Escribe primero tu respuesta y después pide al agente preguntas, no la solución. Por ejemplo: `Vas a construir esta spec. ¿Qué preguntas tendrías que hacerme? No reescribas nada.` El agente puede proponer, pero tú decides y tú respondes por lo que está escrito.

> Nota: En clase probablemente terminarás los ejercicios 1 y 2. Para la revisión necesitas a otra persona: acordad una hora.
>
> Nota: `check.py` se puede equivocar. Una palabra como "muchos" puede estar bien dentro de un nombre. Si ocurre, usa otra palabra.

---

## ✅ Qué vamos a evaluar

- [ ] `uv run check.py` dice `ok` en los cinco ejercicios, y `check.py` no ha cambiado
- [ ] Los 10 requisitos usan el patrón que encaja con su frase, y cada uno se puede comprobar con un número, una hora o un resultado visible
- [ ] Hay 4 musts como máximo, y los motivos hablan del objetivo
- [ ] Cada tarea cita su requisito y dice cómo se comprueba
- [ ] Después del cambio, la spec está al día y el registro explica qué tareas se rehacen y cuáles no
- [ ] `REVIEW.md` tiene las respuestas de otra persona y al menos dos mejoras

> Nota: No hay una única respuesta correcta. Dos personas pueden decidir números distintos y tener razón las dos.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están la carpeta `drills/` y `REVIEW.md`.
2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el botón del **avión de papel**, en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
