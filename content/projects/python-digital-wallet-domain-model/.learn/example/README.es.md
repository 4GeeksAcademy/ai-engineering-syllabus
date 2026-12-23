# Abono de gimnasio: de una descripción a dataclasses (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-digital-wallet-domain-model`. Usa las mismas ideas en otra historia: un diagrama de clases, dataclasses con tipos, un objeto que contiene otros y una operación que puede fallar. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un gimnasio vende abonos con un número de visitas. Cada vez que entra un socio se gasta una visita. Si no le quedan, la puerta no se abre, pero el intento queda registrado.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Dos clases en lugar de cuatro.
- Una operación en lugar de tres.
- Sin archivo JSON: crea los objetos en el código.
- Sin operaciones entre dos objetos. Déjalo para la conversación final.

---

## Qué construir

```mermaid
classDiagram
    class Member {
      +str name
      +int visits_left
      +list~Entry~ entries
      +check_in() Entry
    }
    class Entry {
      +str date
      +str status
    }
    Member "1" --> "0..*" Entry : entries
```

- [ ] Dibuja el diagrama en la pizarra a partir de la descripción, antes de escribir código
- [ ] `Entry` con `date` y `status`, y `Member` con sus tres campos
- [ ] Prueba primero `entries: list[Entry] = []`, leed el error juntos y corrígelo con `field(default_factory=list)`
- [ ] `check_in(date)` gasta una visita, o registra la entrada como `denied`, y siempre retorna la entrada

Ritmo sugerido: 8 minutos para el diagrama, 15 para las clases y 7 para preguntas.

---

## Comprobad juntos

Con un socio al que le queda 1 visita y que entra dos veces:

- [ ] La primera entrada es `allowed` y quedan 0 visitas
- [ ] La segunda es `denied` y siguen quedando 0 visitas, no -1
- [ ] Las dos entradas están en el historial
- [ ] Un segundo socio tiene el historial vacío

---

## Preguntas para conversar

1. ¿Por qué hay que registrar la entrada denegada?
2. Si un socio pudiera regalar visitas a otro, ¿qué clase tendría ese método?
3. ¿Qué línea del diagrama cambiaría si una entrada pudiera pertenecer a dos socios?
