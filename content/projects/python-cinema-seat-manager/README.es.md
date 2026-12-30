# Gestor de asientos de cine en Python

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

El Aurora es un cine de barrio con una sola sala: 8 filas, de la A a la H, con 10 asientos cada una. Lucía vende las entradas y marca los asientos en un plano impreso. El sábado vendió dos veces el mismo asiento y, cuando un cliente llamó para cancelar, no encontró de quién era cada uno.

En la taquilla tiene un ordenador y necesita un programa con un menú:

> "Quiero **ver la sala** en cualquier momento: `L` para los asientos libres y `X` para los ocupados.
>
> Para **reservar**, escribo el asiento, como `B7`, y el nombre del cliente. Si el asiento está ocupado o no existe, avísame y no cambies nada.
>
> Para **cancelar**, escribo el asiento. Dime de quién era la reserva, para comprobar que hablo con la persona correcta. Si el asiento ya estaba libre, avísame también.
>
> Antes de cada película necesito saber **cuántos asientos libres hay en cada fila**, para colocar a los grupos.
>
> Y escribo rápido: `b7` y `B7` son el mismo asiento."

### Lo que verá Lucía

Estas sesiones son el comportamiento exacto que ella aprobó. Tu programa debe mostrar los mismos mensajes, en inglés.

**Sesión 1: reservar, cancelar y volver a reservar**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): b7
Customer name: Ana
Seat B7 booked for Ana.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B7
Customer name: Luis
Seat B7 is already taken.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 1
    1  2  3  4  5  6  7  8  9 10
A   L  L  L  L  L  L  L  L  L  L
B   L  L  L  L  L  L  X  L  L  L
C   L  L  L  L  L  L  L  L  L  L
D   L  L  L  L  L  L  L  L  L  L
E   L  L  L  L  L  L  L  L  L  L
F   L  L  L  L  L  L  L  L  L  L
G   L  L  L  L  L  L  L  L  L  L
H   L  L  L  L  L  L  L  L  L  L

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B7
Booking of Ana for seat B7 cancelled.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B7
Seat B7 is already free. Nothing to cancel.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B7
Customer name: Luis
Seat B7 booked for Luis.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

**Sesión 2: asientos y opciones que no existen**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B11
Customer name: Ana
Seat B11 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): J1
Customer name: Ana
Seat J1 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B0
Seat B0 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 9
Choose a number from 1 to 5.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

La próxima película empieza a las siete. A Lucía le gustaría guardar ya el plano impreso.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Crea `room.py`, que sabe cómo funciona la sala:

   ```python
   ROWS = "ABCDEFGH"
   SEATS_PER_ROW = 10
   FREE = "L"
   TAKEN = "X"


   def create_room():
       return [[FREE for number in range(SEATS_PER_ROW)] for letter in ROWS]
   ```

4. Crea `display.py`, que sabe mostrar las cosas en la pantalla:

   ```python
   from room import ROWS


   def show_room(room):
       header = "  "
       for number in range(1, len(room[0]) + 1):
           header += f"{number:>3}"
       print(header)
       for index, row in enumerate(room):
           line = f"{ROWS[index]} "
           for seat in row:
               line += f"{seat:>3}"
           print(line)
   ```

5. Abre `main.py` y sustituye su contenido por este código:

   ```python
   from display import show_room
   from room import create_room

   room = create_room()

   print("=== Cinema Seat Manager ===")
   print()
   show_room(room)
   ```

6. Ejecútalo desde la terminal, en la carpeta del proyecto. Ya funciona: muestra la sala vacía.

   ```bash
   uv run main.py
   ```

   ```text
   === Cinema Seat Manager ===

       1  2  3  4  5  6  7  8  9 10
   A   L  L  L  L  L  L  L  L  L  L
   B   L  L  L  L  L  L  L  L  L  L
   C   L  L  L  L  L  L  L  L  L  L
   D   L  L  L  L  L  L  L  L  L  L
   E   L  L  L  L  L  L  L  L  L  L
   F   L  L  L  L  L  L  L  L  L  L
   G   L  L  L  L  L  L  L  L  L  L
   H   L  L  L  L  L  L  L  L  L  L
   ```

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Tu programa guarda la información en dos sitios:

- **`room`**, una lista de listas: cada fila es una lista con 10 asientos. `room[1][6]` es el asiento `B7`, porque las posiciones empiezan en 0.
- **`bookings`**, un diccionario: la clave es el asiento y el valor es el cliente, como `{"B7": "Ana"}`.

Los dos deben decir siempre lo mismo. Si un asiento tiene una `X` en la sala pero no está en `bookings`, Lucía tiene un problema. Para evitarlo, usa **una función para cada operación**, y que esa función cambie los dos.

| Archivo | Su tarea |
| ------- | -------- |
| `room.py` | Crear la sala, comprobar si un asiento existe, contar los libres |
| `bookings.py` | Reservar y cancelar |
| `display.py` | Mostrar el menú, la sala y los asientos libres |
| `main.py` | Repetir el menú y llamar a los otros módulos |

Trabaja por etapas. Cada una te deja un programa que funciona, así que pruébalo antes de seguir.

### Etapa 1: El menú

- [ ] Muestra las cinco opciones y pide una, hasta que se elija `5`
- [ ] La opción `1` muestra la sala
- [ ] Cualquier otro texto muestra `Choose a number from 1 to 5.`

**Resultado esperado:**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 1
    1  2  3  4  5  6  7  8  9 10
A   L  L  L  L  L  L  L  L  L  L
B   L  L  L  L  L  L  L  L  L  L
C   L  L  L  L  L  L  L  L  L  L
D   L  L  L  L  L  L  L  L  L  L
E   L  L  L  L  L  L  L  L  L  L
F   L  L  L  L  L  L  L  L  L  L
G   L  L  L  L  L  L  L  L  L  L
H   L  L  L  L  L  L  L  L  L  L

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: x
Choose a number from 1 to 5.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Etapa 2: Reservar un asiento

- [ ] Escribe una función que diga si un asiento existe. Las filas van de la A a la H y los asientos del 1 al 10
- [ ] Crea `bookings.py` con una función que reserve un asiento: cambia la sala, guarda el cliente y retorna el mensaje
- [ ] Rechaza los asientos ocupados y los que no existen, sin cambiar nada
- [ ] Acepta letras minúsculas. `"b7".upper()` te da `"B7"`

**Resultado esperado:**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): c1
Customer name: Luis
Seat C1 booked for Luis.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): C1
Customer name: Ana
Seat C1 is already taken.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): Z3
Customer name: Ana
Seat Z3 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Etapa 3: Cancelar una reserva

- [ ] Escribe una función que libere el asiento, elimine la reserva y retorne un mensaje con el nombre del cliente
- [ ] Si el asiento ya está libre, retorna el mensaje y no cambies nada

**Resultado esperado**, después de reservar `C1` para Luis:

```text
1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: c1
Booking of Luis for seat C1 cancelled.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: C1
Seat C1 is already free. Nothing to cancel.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Etapa 4: Asientos libres por fila

- [ ] Escribe una función en `room.py` que retorne un diccionario con los asientos libres de cada fila
- [ ] Muestra cada fila y el total

**Resultado esperado**, después de reservar `A1`, `A2` y `H10`:

```text
1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 4
Row A: 8 free
Row B: 10 free
Row C: 10 free
Row D: 10 free
Row E: 10 free
Row F: 10 free
Row G: 10 free
Row H: 9 free
Total: 77 free

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Comprueba tu trabajo

- [ ] Ejecuta las dos sesiones y compara tu salida con ellas
- [ ] Reserva `A1` y muestra la sala: solo debe aparecer una `X`. Si cambia toda la columna, tus filas son la misma lista
- [ ] Prueba los asientos `B0`, `B-1`, `J1`, `B07` y un texto vacío. Ninguno existe
- [ ] Cancela un asiento y vuelve a reservarlo para otra persona

### Reto extra (opcional)

Añade una opción que encuentre los dos primeros asientos libres que estén juntos en la misma fila.

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: variables, condicionales, bucles, funciones, módulos, listas, tuplas, sets y diccionarios. Los archivos y las clases están fuera del alcance de este proyecto: las reservas se pierden al cerrar el programa.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Para convertir `B7` en posiciones, recuerda que un texto funciona como una lista: `"B7"[0]` es `"B"` y `"B7"[1:]` es `"7"`. `"ABCDEFGH".index("B")` te da `1`.
>
> Nota: `int()` detiene el programa si el texto no es un número. Comprueba que el asiento existe antes de usarlo. Puedes compararlo con los nombres de los asientos reales, uno por uno.

---

## ✅ Qué vamos a evaluar

- [ ] El programa se ejecuta con `uv run main.py` y las cinco opciones del menú funcionan
- [ ] Los mensajes coinciden con las sesiones de ejemplo
- [ ] Un asiento ocupado y un asiento que no existe se rechazan sin cambiar nada
- [ ] Cancelar un asiento libre muestra un mensaje y no cambia nada
- [ ] Un asiento cancelado se puede volver a reservar
- [ ] La sala y el diccionario coinciden siempre
- [ ] Cada fila es una lista independiente
- [ ] El código está organizado en módulos, con una función por operación

> Nota: No se evalúan el reto extra ni un nombre de cliente vacío.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que están `main.py`, `room.py`, `bookings.py` y `display.py`.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add cinema seat manager"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
