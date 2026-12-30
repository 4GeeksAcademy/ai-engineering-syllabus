# Caja de tienda por consola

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

Marta lleva una pequeña tienda de barrio. La semana pasada se le rompió la caja registradora y desde entonces suma las compras a mano en una libreta. Dos veces olvidó el descuento que promete en las compras grandes, y una vez se lo hizo a alguien que no había gastado lo suficiente. Además, al cerrar tiene que volver a sumar todos los tickets para saber cómo ha ido el día.

La caja nueva está en camino. Mientras llega, tiene un portátil viejo en el mostrador y necesita un programa que pueda usar desde la terminal. Ella escribe los precios y el programa hace las cuentas.

Así te explicó su trabajo:

> "Atiendo a los clientes de uno en uno. Escribo el precio de cada artículo, uno a uno, y cuando el cliente no lleva nada más escribo `done`. Entonces quiero el recibo: cuántos artículos, el subtotal, el descuento y el total.
>
> Si una compra **supera los $100**, descuento el 10 % de toda la compra. Con $100 exactos no se superan los $100, así que ahí no hay descuento. Quiero ver la línea del descuento en todos los recibos, aunque sea cero.
>
> A veces se me va el dedo y escribo un cero o un precio negativo. No lo cuentes: avísame y vuelve a preguntarme.
>
> Trabajo en turnos cortos, de **5 clientes como máximo**. Si quiero cerrar antes, escribo `quit` cuando me preguntes por el siguiente cliente. Entonces enséñame cómo ha ido el turno."

Mientras la veías trabajar notaste algo más: hay personas que llegan al mostrador y se van sin comprar nada. Marta escribe `done` directamente. Esa persona gasta una de las 5 atenciones, pero no recibe recibo ni cuenta como cliente atendido.

### Lo que verá Marta

Las sesiones siguientes son el comportamiento exacto que ella aprobó. Tu programa debe mostrar los mismos mensajes, en inglés, y los mismos números. El texto después de cada dos puntos es lo que escribe la persona en la caja; cuando no aparece nada después de `quit to close):`, solo pulsó Enter.

**Sesión 1: precios rechazados y cierre anticipado con `quit`**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 12.50
Item 2 price (or done): 0
Price must be greater than zero. Try again.
Item 2 price (or done): -3
Price must be greater than zero. Try again.
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 20.25
Item 2 price (or done): done

--- Receipt: customer 2 ---
Items: 1
Subtotal: $20.25
Discount: $0.00
Total: $20.25

Customer 3 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 3
Grand total: $40.00
Average per customer: $20.00
```

**Sesión 2: $100 exactos, más de $100 y un cliente que no compra nada**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.00
Discount: $0.00
Total: $100.00

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 2 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 4 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 4
Grand total: $190.18
Average per customer: $95.09
```

**Sesión 3: un turno completo que se cierra solo después de 5 atenciones**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 15.00
Item 2 price (or done): 4.50
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.50
Discount: $0.00
Total: $19.50

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 80
Item 2 price (or done): 45.50
Item 3 price (or done): done

--- Receipt: customer 2 ---
Items: 2
Subtotal: $125.50
Discount: $12.55
Total: $112.95

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): 9.99
Item 2 price (or done): done

--- Receipt: customer 3 ---
Items: 1
Subtotal: $9.99
Discount: $0.00
Total: $9.99

Customer 4 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 5 of 5 (Enter to start, quit to close):
Item 1 price (or done): 30
Item 2 price (or done): 22.75
Item 3 price (or done): done

--- Receipt: customer 5 ---
Items: 2
Subtotal: $52.75
Discount: $0.00
Total: $52.75

=== Day summary ===
Customers served: 4
Items sold: 7
Grand total: $195.19
Average per customer: $48.80
```

Si Marta escribe `quit` antes del primer cliente, no hay promedio que calcular:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 0
Items sold: 0
Grand total: $0.00
Average per customer: not available (no customers served)
```

### Conviene saber: los ordenadores y los céntimos

Python guarda los números decimales con un margen de error diminuto. Casi nunca se ve, pero importa cuando comparas dinero. Por ejemplo, `89.92 + 9.04 + 1.04` debería dar exactamente 100, pero Python obtiene un número un poco mayor, y tu programa podría hacer un descuento que Marta nunca prometió.

`round(amount, 2)` te da la cantidad redondeada a 2 decimales. Úsalo si quieres proteger tu programa de este problema. Es una pista, no un requisito.

Marta abre otra vez mañana por la mañana. Dale una caja en la que pueda confiar.

---

## 🌱 Cómo iniciar el proyecto

1. Crea tu propia copia del proyecto: abre la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), elige un nombre, selecciona **Public** y crea el repositorio.

2. Abre **tu** repositorio de una de estas dos formas:
   - **En tu ordenador (recomendado):** instala [Git](https://git-scm.com/downloads) y [uv](https://docs.astral.sh/uv/getting-started/installation/), clona tu repositorio y abre la carpeta en tu editor. La primera vez, `uv` también descarga la versión correcta de Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** pulsa _Code → Codespaces → Create codespace on main_. Ya tiene todo instalado.

3. Abre `main.py` y sustituye su contenido por este código inicial. Ya funciona: muestra el recibo de un cliente que todavía no ha comprado nada.

   ```python
   MAX_CUSTOMERS = 5
   DISCOUNT_THRESHOLD = 100.00
   DISCOUNT_RATE = 0.10

   print("=== Console Shop Checkout ===")

   # This customer starts with nothing
   item_count = 0
   subtotal = 0.0
   discount = 0.0

   # Stage 1: read the prices here

   total = subtotal - discount

   print()
   print("--- Receipt: customer 1 ---")
   print(f"Items: {item_count}")
   print(f"Subtotal: ${subtotal:.2f}")
   print(f"Discount: ${discount:.2f}")
   print(f"Total: ${total:.2f}")
   ```

4. Ejecútalo desde la terminal, en la carpeta del proyecto:

   ```bash
   uv run main.py
   ```

   Verás este recibo:

   ```text
   === Console Shop Checkout ===

   --- Receipt: customer 1 ---
   Items: 0
   Subtotal: $0.00
   Discount: $0.00
   Total: $0.00
   ```

`uv` es la herramienta que ejecuta tu programa con la versión correcta de Python. Por ahora solo necesitas este comando; en la próxima clase aprenderás cómo funciona.

📗 Instrucciones detalladas: [Cómo iniciar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

Trabaja por etapas. Cada una te deja un programa que funciona, así que pruébalo antes de seguir. Puedes mover y cambiar el código inicial a medida que tu programa crece.

### Etapa 1: Un cliente

- [ ] Lee los precios de los artículos uno a uno hasta que se escriba `done`
- [ ] Muestra la cantidad de artículos y el subtotal, con 2 decimales

**Resultado esperado.** Con dos artículos, deberías ver:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 12.50
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75
```

### Etapa 2: Precios incorrectos

- [ ] Rechaza cualquier precio de cero o menos, muestra el mensaje y vuelve a pedir el mismo artículo

**Resultado esperado.** Con un precio cero y otro negativo, deberías ver:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 12.50
Item 2 price (or done): 0
Price must be greater than zero. Try again.
Item 2 price (or done): -3
Price must be greater than zero. Try again.
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75
```

### Etapa 3: El descuento

- [ ] Aplica el descuento del 10 % solo cuando el subtotal supera los $100
- [ ] Muestra el descuento y el total en todos los recibos, con 2 decimales

**Resultado esperado.** Con una compra de más de $100, deberías ver:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18
```

### Etapa 4: El turno completo

- [ ] Antes de cada cliente, pregunta si se empieza o se cierra: Enter empieza, `quit` cierra la caja
- [ ] Atiende 5 veces como máximo y después cierra sin volver a preguntar
- [ ] Asegúrate de que cada recibo incluya solo los artículos de ese cliente

**Resultado esperado.** Con dos clientes, deberías ver un recibo para cada uno. El segundo empieza desde cero:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 8.50
Item 2 price (or done): done

--- Receipt: customer 2 ---
Items: 1
Subtotal: $8.50
Discount: $0.00
Total: $8.50

Customer 3 of 5 (Enter to start, quit to close): quit
```

### Etapa 5: Resumen y casos especiales

- [ ] Muestra los clientes atendidos, los artículos vendidos, el total general y el promedio por cliente, con 2 decimales en las cantidades de dinero
- [ ] Calcula el total general y el promedio después de los descuentos
- [ ] No muestres recibo cuando el cliente no lleva artículos
- [ ] Muestra el mensaje "not available" en lugar del promedio cuando no se atendió a nadie

**Resultado esperado.** Con un cliente que no compra nada, deberías ver el programa completo:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): 8.50
Item 2 price (or done): done

--- Receipt: customer 3 ---
Items: 1
Subtotal: $8.50
Discount: $0.00
Total: $8.50

Customer 4 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 3
Grand total: $98.68
Average per customer: $49.34
```

### Comprueba tu trabajo

- [ ] Ejecuta las tres sesiones de ejemplo y compara tu salida con ellas, línea por línea
- [ ] Prueba `quit` antes del primer cliente

⚠️ **IMPORTANTE:** Usa solo lo que has aprendido hasta ahora: variables, conversiones, operadores, f-strings, `input()`, `print()`, `if` / `elif` / `else`, `for` con `range`, `while`, `break` y `continue`. No escribas funciones propias ni intentes guardar todos los precios: el recibo solo necesita cuántos artículos hubo y cuánto suman.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: `input()` siempre te da texto. Piensa qué debe ocurrir primero: comprobar si es `done` o convertir el texto en un número.
>
> Nota: Si se escribe algo que no es un número, como `abc`, el programa se detiene con un error. Es lo esperado: controlar ese error está fuera del alcance de este proyecto.

---

## ✅ Qué vamos a evaluar

- [ ] El programa se ejecuta con `uv run main.py` y termina sin errores en las sesiones de ejemplo
- [ ] Cada cliente termina cuando se escribe `done`
- [ ] La caja se cierra con `quit`, o sola después de 5 atenciones
- [ ] Los precios de cero o negativos se rechazan y nunca se suman al recibo ni al resumen
- [ ] El descuento se aplica por encima de $100, y no con $100 exactos
- [ ] Los recibos y el resumen coinciden con las sesiones de ejemplo
- [ ] Un cliente sin artículos no recibe recibo ni cuenta como atendido
- [ ] El resumen funciona cuando no se atendió a ningún cliente
- [ ] El programa combina bucles anidados, condicionales, contadores y acumuladores, usando solo los temas indicados arriba

> Nota: No se evalúan el texto que no es un número ni el uso de `round()`.

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu repositorio de GitHub.

1. **Actualiza tu repositorio.** Sube tus últimos cambios y comprueba en GitHub que `main.py` tiene tu programa terminado.

   Estos pasos son un ejemplo. `git status` te muestra los archivos que cambiaste: escribe sus nombres en lugar de `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add console shop checkout"
   git push
   ```

2. **Comprueba que es público.** Abre la URL en una ventana privada del navegador. Si ves tu código, quien lo revise también podrá verlo.

3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
