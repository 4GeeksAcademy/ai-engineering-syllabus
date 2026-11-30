---
title: "¿Por qué los modelos de 4Geeks no son siempre los más comerciales?"
description: "Descubre por qué entrenar con modelos menos potentes te hace mejor ingeniero de IA: límites reales de presupuesto en empresas, mejores especificaciones y errores visibles que puedes corregir."
author: "@marcogonzalo"
tags:
  [
    "AI Engineering",
    "LLMs",
    "Prompt Engineering",
    "Specifications",
    "Cost Management",
  ]
---

# 🧠 ¿Por qué los modelos de 4Geeks no son siempre los más comerciales?

<!-- hide -->

_These instructions are also available in [English](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/why-4geeks-models-are-not-always-the-most-powerful/why-4geeks-models-are-not-always-the-most-powerful.md)._

<!-- endhide -->

Durante el avance por el curso, es probable encontrarse con este pensamiento: "Con un modelo más poderoso, esto habría salido a la primera". Puede que tengas razón. Precisamente por eso hemos optado por no hacerlo. Evitamos que se retire la atención de lo importante: la calidad del prompt o de las especificaciones.

Esta lección explica el criterio educativo detrás de los modelos disponibles durante el programa. No se trata de ahorrar a costa tuya. Entrenar con modelos que necesitan más guía desarrolla tres capacidades que vas a necesitar en cualquier rol profesional de IA: trabajar dentro de límites de presupuesto reales, escribir especificaciones precisas y ver tus propios errores antes de que un modelo los esconda.

## 💸 Las empresas ya están limitando el acceso a los modelos más potentes

Los modelos más potentes también son los más caros por token, y los flujos agénticos multiplican ese coste: una sola tarea puede disparar decenas de llamadas, contextos largos y reintentos. Un equipo que usa el modelo más potente por defecto puede agotar el presupuesto mensual en pocos días.

Por eso, cada vez más empresas ponen barreras sobre quién puede usar qué modelo y para qué:

- **Topes de gasto** por usuario, equipo o proyecto, con alertas y cortes automáticos.
- **Listas de modelos permitidos**: el modelo estrella solo para tareas concretas (razonamiento complejo, revisiones críticas) y modelos más pequeños para todo lo demás.
- **Políticas de enrutamiento**: un modelo barato atiende primero la petición y solo escala cuando hace falta.
- **Revisiones de consumo**: alguien pregunta por qué una funcionalidad cuesta diez veces más de lo estimado.

En ese entorno, la ingeniería valiosa no es la que obtiene buenos resultados con potencia ilimitada. Es la que obtiene **resultados suficientemente buenos con el modelo más barato que resuelve el problema**, y sabe justificar cuándo merece la pena escalar.

```mermaid
flowchart LR
  req[Petición] --> small[Modelo pequeño o medio]
  small -->|Suficientemente bueno| done[Respuesta]
  small -->|No pasa el control de calidad| big[Modelo más potente]
  big --> done
```

Si aprendes solo con el modelo más potente, tu primer trabajo se sentirá como un retroceso o un estancamiento. Si aprendes con modelos limitados, te parecerá lo normal, o mejor, que tus habilidades ganan poder.

## 🗣️ Los modelos que necesitan guía entrenan tu comunicación

Un modelo con menos capacidad no "adivina" tu intención tan bien. Necesita contexto, restricciones, ejemplos y una definición clara de cuándo la tarea está terminada. Al principio incomoda, y esa incomodidad es el entrenamiento.

Cada vez que tienes que precisar una instrucción, practicas las habilidades que más importan en la Ingeniería de IA:

- **Descomponer un problema** en pasos que un modelo pueda seguir.
- **Escribir especificaciones** con entradas, salidas, restricciones y criterios de aceptación.
- **Dar contexto de forma deliberada**: qué archivos, qué datos, qué convenciones.
- **Iterar con evidencia**: leer la salida, encontrar dónde la instrucción era ambigua y corregir la instrucción en lugar de reintentar a ciegas.

Compara estas dos peticiones:

```text
Haz una vista para mostrar un usuario.
```

```text
Crea un endpoint para obtener un usuario por id que:
- Devuelve OK con id, email y fecha de creación cuando el usuario existe.
- Devuelve Not Found con el mensaje "User not found" cuando no existe.
- Usa el acceso a datos de usuarios que ya existe en el proyecto.
- Incluye tests para ambos casos.
No modifiques otros endpoints.
```

Un modelo más pequeño normalmente fallará con la primera y acertará con la segunda. Un modelo muy potente puede producir algo aceptable con ambas, y no aprenderás por qué la segunda es mejor. Esa segunda petición es también lo que necesita de ti un compañero, un revisor o un cliente. Una buena especificación también sirve para las personas.

## 🙈 Un modelo muy potente puede esconder tus errores

Esta es la razón más importante. Un modelo muy capaz rellena los huecos por su cuenta: asume el requisito que faltaba, elige un valor por defecto razonable, corrige tus nombres inconsistentes y completa la tarea. El resultado funciona, así que sigues adelante.

Lo que perdiste:

- **Nunca viste el hueco.** La ambigüedad de tu petición sigue ahí; el modelo simplemente la tapó.
- **No distingues tu aporte del del modelo.** ¿La solución funcionó porque tu diseño era correcto o porque el modelo lo ignoró?
- **El error vuelve más tarde**: cuando el modelo adivina distinto, cuando cambias a un modelo más barato o cuando la misma instrucción vaga llega a un compañero humano.

Con un modelo que necesita más guía, el fallo aparece de inmediato y señala la causa. El modelo siguió tu instrucción al pie de la letra, y la salida muestra exactamente dónde estaba incompleta. En ese ciclo de retroalimentación es donde ocurre el aprendizaje.

> Un error visible te enseña algo. Un error que el modelo corrigió en silencio no te enseña nada, y volverá a aparecer en producción.

## 🧭 Cómo aprovecharlo durante el programa

- Cuando la salida sea incorrecta, **pregúntate primero qué faltaba en tu instrucción**, no "qué modelo lo haría mejor".
- Lleva un registro breve de las correcciones que resolvieron un fallo (restricción ausente, ejemplo ausente, archivo ausente). Ahí están tus puntos ciegos recurrentes.
- Antes de pedir código, escribe los criterios de aceptación. Si no puedes escribirlos, el problema no es el modelo.
- Trata el modelo más potente como una herramienta a la que escalas, no como la opción por defecto. Si tienes acceso a él, úsalo para comparar resultados, no para saltarte el razonamiento.

## ✅ Autoevaluación: ¿estás aprendiendo o solo delegando?

- Puedes explicar por qué falló el modelo en una frase que apunte a tu instrucción o a tu contexto.
- Tus peticiones incluyen detalles como entradas, salidas, restricciones y una definición de completado explícitas.
- Puedes nombrar al menos un error recurrente que hayas corregido en tus especificaciones.
- La misma especificación sería clara para un compañero humano sin explicaciones adicionales.
- Sabes decir cuándo una tarea justifica un modelo más caro y cuándo no.

## Conclusión

**Los modelos del programa son una elección deliberada**. Reflejan los límites de presupuesto que encontrarás en empresas reales, te obligan a comunicarte con precisión y mantienen tus errores visibles para que aprendas de ellos. Un buen ingeniero consigue resultados fiables con herramientas limitadas. Cuando dominas eso, un modelo más potente te hace más rápido en lugar de cubrirte.\*\*
