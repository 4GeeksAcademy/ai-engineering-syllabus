# Ejercicio 3: Spec, plan o tarea

## Parte A

- **Spec:** qué hace el sistema, visto desde fuera. Seguiría siendo verdad con otra tecnología.
- **Plan:** cómo lo construirás: partes, herramientas y decisiones.
- **Tarea:** un trozo pequeño de trabajo que puedes terminar y comprobar.

Escribe `spec`, `plan` o `tarea`.

| # | Frase | ¿Cuál es? |
| --- | --- | --- |
| 1 | Cuando una persona cancela, el sistema debe liberar esa hora | |
| 2 | Las citas se guardan en un archivo JSON | |
| 3 | Escribir la función `free_times(day)` y su test | |
| 4 | El sistema no debe mostrar el teléfono de una persona a otras | |
| 5 | Los mensajes se envían desde un solo módulo, `messages.py` | |
| 6 | Añadir el campo `reason` al modelo `Appointment` | |
| 7 | Una cita dura 20 minutos, y 40 si es la primera | |
| 8 | Pydantic valida los datos del formulario | |
| 9 | Cambiar el texto del botón de "Enviar" a "Reservar" | |
| 10 | Si un mensaje no se entrega, entonces el sistema debe mostrarlo en la lista de llamadas | |
| 11 | Las reglas del calendario no saben nada de los mensajes | |
| 12 | Preparar 5 citas de ejemplo para los tests | |

## Parte B

Escribe entre 3 y 5 tareas para este requisito. Cada una dice de qué requisito sale y cómo se comprueba.

- **R1** (evento): Cuando una persona cancela una cita, el sistema debe liberar su hora y enviarle un mensaje.

El formato de una tarea:

> - [ ] **T0** (R0): Escribir la función que busca un libro por su título. Comprobación: el test `test_search_finds_a_book` pasa.

