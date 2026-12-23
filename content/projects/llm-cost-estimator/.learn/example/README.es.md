# Presupuesto de mudanza: funciones en módulos (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 25 minutos) para `llm-cost-estimator`. Usa las mismas ideas en otra historia: una función por cálculo, tres módulos, un valor por defecto y una librería instalada con `uv`. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Una empresa de mudanzas cobra por distancia y por hora de trabajo. Una clienta quiere saber el precio de su mudanza antes de reservarla.

### Alcance

Es más pequeño que el proyecto del estudiante, a propósito:

- Una empresa en lugar de dos modelos, así que no hay diferencia que calcular.
- Dos cálculos en lugar de cinco.
- No rechaza números negativos. Déjalo para la conversación final.

---

## Qué construir

- [ ] `quote.py`: `distance_cost(km, price_per_km)` y `move_cost(km, hours, price_per_km, price_per_hour)`, que reutiliza la primera
- [ ] `display.py`: `format_money(amount, decimals=2)` y una tabla de `rich` con los tres importes
- [ ] `main.py`: pide los datos y llama a los otros módulos, sin cálculos
- [ ] Instala la librería con `uv add rich`

Ritmo sugerido: 8 minutos para `quote.py`, 10 para la tabla y 7 para ejecutarlo desde un clon nuevo y resolver preguntas.

---

## Comprobad juntos

Con 40 km, 3 horas, $0.75 por km y $45.50 por hora, calculad primero el resultado a mano:

- [ ] Distancia: 40 × 0.75 = $30.00
- [ ] Trabajo: 3 × 45.50 = $136.50
- [ ] Total: $166.50
- [ ] Después de borrar la carpeta `.venv`, `uv run main.py` sigue funcionando

---

## Preguntas para conversar

1. ¿Qué archivo abrirías si la empresa cambiara la forma de calcular el precio? ¿Y si quisiera otro símbolo de moneda?
2. ¿Por qué `move_cost` llama a `distance_cost` en lugar de repetir la multiplicación?
3. ¿Qué debería ocurrir si la clienta escribe -40 km, y en qué archivo lo escribirías?
