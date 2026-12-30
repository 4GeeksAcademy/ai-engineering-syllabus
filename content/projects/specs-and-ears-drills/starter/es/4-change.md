# Ejercicio 4: El cambio

La primera versión estaba terminada: todas las tareas están hechas. Esta mañana llegó este mensaje:

> "Dos cosas. El recordatorio de 24 horas llega tarde, la gente ya ha hecho otros planes. **Que sea 48 horas antes.**
>
> Y las cancelaciones: si quedan **menos de 24 horas**, ya no se puede cancelar en la página. Tienen que llamarnos, porque necesitamos ocupar esa hora. Todo lo demás sigue igual."

1. **Edita primero la spec.** Cambia los requisitos que ya no son verdad y añade los que falten
2. **Después, las tareas.** Escribe `[ ]` en las que hay que hacer otra vez, y cambia su texto si hace falta. Añade las nuevas. Las que no se ven afectadas siguen con `[x]`
3. Completa el registro

## Spec

- **R1** (siempre): El sistema debe guardar el animal, la persona, el motivo y la hora de cada cita.
- **R2** (evento): Cuando una persona reserva una cita, el sistema debe enviar una confirmación en 1 minuto o menos.
- **R3** (evento): Cuando quedan 24 horas para una cita, el sistema debe enviar un recordatorio a la persona.
- **R4** (evento): Cuando una persona cancela una cita en la página, el sistema debe liberar su hora.
- **R5** (no deseado): Si la hora ya está ocupada, entonces el sistema debe rechazar la cita y mostrar las 3 horas libres siguientes.

## Tareas

- [x] **T1** (R1): Escribir el modelo `Appointment`. Comprobación: el test con un campo que falta termina con un mensaje claro.
- [x] **T2** (R2): Enviar la confirmación. Comprobación: el test encuentra un mensaje después de una reserva.
- [x] **T3** (R3): Escribir `needs_reminder(appointment, now)`. Comprobación: los tests con 25, 24 y 23 horas pasan.
- [x] **T4** (R3): Ejecutar los recordatorios cada hora. Comprobación: dos ejecuciones seguidas envían un solo mensaje.
- [x] **T5** (R4): Escribir `cancel(appointment)`. Comprobación: su hora aparece otra vez entre las libres.
- [x] **T6** (R4): Mostrar el botón "Cancelar" en cada cita. Comprobación: abrir la página y cancelar una.
- [x] **T7** (R5): Rechazar una hora ocupada y mostrar 3 libres. Comprobación: el test reserva dos veces la misma hora.

## Registro del cambio

| # | Qué cambia | Requisitos | Tareas que se rehacen o nuevas | Tareas que siguen igual, y por qué |
| --- | --- | --- | --- | --- |
| 1 | El recordatorio | | | |
| 2 | Las cancelaciones | | | |
