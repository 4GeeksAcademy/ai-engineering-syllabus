# Préstamos de una biblioteca: de archivos a archivos (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 30 minutos) para `python-incident-report-file-processor`. Usa las mismas ideas en otra historia: leer un CSV, tomar los límites de un archivo YAML, convertir tipos y escribir un resumen JSON. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una biblioteca quiere un resumen semanal de sus préstamos: cuántos libros se devolvieron, la media de días y un aviso si hay demasiados préstamos con retraso.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- 6 filas en lugar de 100, para poder comprobar el resultado a mano.
- Un archivo de salida en lugar de dos.
- Dos reglas de validación en lugar de ocho.

---

## Qué construir

`loans.csv`:

```csv
loan_id,reader_email,days
L-1,ana@example.com,5
L-2,luis@example.com,21
L-3,,8
L-4,eva@example.com,
L-5,tom@example.com,abc
L-6,sara@example.com,16
```

`limits.yaml`:

```yaml
max_days: 15
max_late_loans: 1
```

- [ ] Lee los dos archivos con rutas relativas al script
- [ ] Rechaza las filas sin email y las filas cuyos días no son dígitos. Un valor vacío significa que el libro no se ha devuelto: es válido y pasa a ser `None`
- [ ] Calcula la media solo con los libros devueltos
- [ ] Escribe `summary.json`, sin emails

Ritmo sugerido: 8 minutos para leer, 12 para validar y 10 para el resumen y las preguntas.

---

## Comprobad juntos

```json
{
  "total": 6,
  "valid": 4,
  "invalid": 2,
  "average_days": 14.0,
  "late_loans": 2,
  "alert": true
}
```

- [ ] Las filas inválidas son `L-3` y `L-5`
- [ ] La media es (5 + 21 + 16) / 3. `L-4` no cuenta como 0
- [ ] Con `max_late_loans: 2`, la alerta pasa a `false` sin cambiar el código

---

## Preguntas para conversar

1. ¿Qué pasaría con la media si un valor vacío se convirtiera en 0?
2. ¿Por qué los límites están en un archivo YAML y no en el código?
3. ¿Qué datos de este archivo no deberían aparecer nunca en un repositorio público?
