# Lista de invitados en la puerta: buscar y medir (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `sorted-id-lookup-tool`. Usa las mismas ideas en otra historia: dos formas de buscar, una medición justa y una conclusión apoyada en números. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un festival comprueba en la puerta si cada código está en la lista de invitados. Con 2000 invitados nadie nota la espera. Este año serán 200 000.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Dos estrategias, lineal y binaria, en lugar de tres. Deja el diccionario para la conversación final.
- Códigos que son números enteros, sin archivos.
- Sin programa para consultar invitados: solo la medición.

---

## Qué construir

- [ ] Antes de programar, buscad 23 en `[4, 8, 15, 16, 23, 42]` en la pizarra con las dos estrategias
- [ ] `linear_search` y `binary_search`, que retornan la posición o `-1`
- [ ] Una lista con `list(range(0, 400_000, 2))`. Faltan todos los números impares, así que es fácil buscar invitados que no están
- [ ] Mide 50 códigos ausentes con 2000 y 200 000 invitados

Ritmo sugerido: 5 minutos en la pizarra, 12 para el código y 8 para leer los resultados.

---

## Comprobad juntos

- [ ] En la pizarra: la búsqueda lineal compara 5 números y la binaria examina 2 (15 y después 23), con el medio en `(low + high) // 2`
- [ ] El primer código, el último y uno ausente funcionan con las dos
- [ ] Con 100 veces más invitados, el tiempo de la lineal crece unas 100 veces y el de la binaria apenas cambia

---

## Preguntas para conversar

1. ¿Por qué buscamos los mismos códigos con las dos estrategias?
2. Esta lista se creó ya ordenada. ¿Qué coste no estamos viendo?
3. ¿Qué ganarías y qué perderías con un diccionario?
