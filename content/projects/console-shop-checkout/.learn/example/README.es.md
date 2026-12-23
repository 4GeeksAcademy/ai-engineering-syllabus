# Estación de carga de furgonetas: bucles anidados en la consola (Ejemplo de clase)

> **Para instructores:** Demostración breve en vivo (unos 20 minutos) para `console-shop-checkout`. Usa las mismas ideas en otra historia: un bucle dentro de otro, una palabra que termina la entrada, validación y totales. Los estudiantes siguen el enunciado completo del `README.es.md` en la raíz del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una empresa de reparto carga hasta 3 furgonetas cada mañana. En cada una, la persona encargada escribe el peso de cada paquete y al final `full`. Una furgoneta que lleva **más de 50 kg** paga un recargo fijo de $15. Al terminar, la gerencia quiere los totales de la mañana.

### Nota de alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- 3 furgonetas en lugar de 5 clientes.
- Un recargo fijo en lugar de un descuento en porcentaje.
- Una línea por furgoneta en lugar de un recibo completo.
- Sin promedio y sin caso especial para una furgoneta vacía. Deja ambos para la conversación final, porque los estudiantes deben resolverlos en el proyecto.

---

## Qué construir

### Primero una furgoneta (bucle interno)

- [ ] Leer pesos hasta que se escriba `full`
- [ ] Comprobar `full` antes de convertir el texto en número
- [ ] Rechazar pesos de cero o menos y volver a preguntar
- [ ] Contar los paquetes y sumar el peso
- [ ] Añadir el recargo de $15 solo por encima de 50 kg

### Después varias furgonetas (bucle externo)

- [ ] Repetir hasta 3 furgonetas, o hasta que se escriba `close`
- [ ] Reiniciar la cuenta de paquetes y el peso en cada furgoneta
- [ ] Llevar totales separados para toda la mañana

Ritmo sugerido: 8 minutos para una furgoneta, 7 para el bucle externo y 5 para la traza y las preguntas.

---

## Verificar en grupo

Haz la traza de esta sesión a mano en la pizarra antes de ejecutarla:

```text
Van 1 of 3 (Enter to load, close to finish):
Package 1 weight (or full): 30
Package 2 weight (or full): 20
Package 3 weight (or full): full
Van 1: 2 packages, 50.0 kg, fee $0.00
Van 2 of 3 (Enter to load, close to finish):
Package 1 weight (or full): 25.5
Package 2 weight (or full): -4
Weight must be greater than zero.
Package 2 weight (or full): 26
Package 3 weight (or full): full
Van 2: 2 packages, 51.5 kg, fee $15.00
Van 3 of 3 (Enter to load, close to finish): close
Vans: 2, packages: 4, fees: $15.00
```

- [ ] El peso rechazado no cambia el número de paquete
- [ ] Con 50 kg exactos no hay recargo
- [ ] La segunda furgoneta empieza desde cero
- [ ] Con 3 furgonetas, el programa termina sin preguntar por una cuarta

---

## Preguntas para conversar

1. ¿Qué pasa si `packages` y `weight` empiezan antes del bucle externo en lugar de dentro?
2. ¿Por qué el bucle externo es un `for` y el interno un `while`?
3. Si la gerencia quisiera también el peso promedio por furgoneta, ¿qué podría fallar cuando no se cargó ninguna?
