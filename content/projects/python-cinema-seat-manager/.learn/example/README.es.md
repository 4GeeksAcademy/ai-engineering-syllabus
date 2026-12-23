# Tablero de llaves de un hotel: listas anidadas y un diccionario (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `python-cinema-seat-manager`. Usa las mismas ideas en otra historia: una lista de listas, un diccionario que debe coincidir con ella y una función por operación. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un hotel pequeño tiene 3 plantas con 4 habitaciones cada una. En recepción quieren ver qué habitaciones están ocupadas y quién está en cada una. La habitación `203` está en la planta 2 y es la tercera.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- 3 × 4 habitaciones en lugar de 8 × 10 asientos.
- Dos operaciones, registrar la entrada y mostrar, en lugar de cuatro.
- Sin menú: llama a las funciones una detrás de otra.
- Sin registrar la salida. Déjalo para la conversación final.

---

## Qué construir

- [ ] `create_hotel()` retorna una lista de listas con `"-"` en cada habitación
- [ ] `show_hotel(hotel)` imprime una línea por planta
- [ ] `check_in(hotel, guests, floor, room, name)` marca la habitación con `"#"`, guarda el huésped y retorna un mensaje
- [ ] Rechaza una habitación ocupada y una que no existe

Empieza con `[["-"] * 4] * 3` a propósito. Registra a un huésped y deja que la clase vea que cambian las tres plantas. Después, corrígelo.

Ritmo sugerido: 8 minutos para la lista de listas, 10 para registrar la entrada y 7 para preguntas.

---

## Comprobad juntos

- [ ] La habitación 203 es `hotel[1][2]`
- [ ] Después de registrar la 203, solo cambia la planta 2
- [ ] La habitación 200 se rechaza. Sin la comprobación, la posición `-1` sería la última habitación
- [ ] Registrar otra vez la 203 no cambia ni la lista ni el diccionario

---

## Preguntas para conversar

1. ¿Qué podría salir mal si una parte del programa cambia `hotel` y otra parte cambia `guests`?
2. ¿Por qué la posición `-1` no da error?
3. ¿Qué debe cambiar `check_out`, y en qué orden harías las comprobaciones?
