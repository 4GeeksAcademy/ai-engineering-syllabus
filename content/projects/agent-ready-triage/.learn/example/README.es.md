# La caja fuerte del museo (ejemplo de clase)

> **Para instructores:** Demostración corta en vivo (unos 20 minutos) para `agent-ready-triage`. Usa las mismas ideas en otra historia: lo que un asistente no puede saber y una protección que reduce el riesgo sin eliminarlo. Los estudiantes siguen el enunciado completo del `README.md` principal del proyecto.

_These instructions are also available in [English](./README.md)._

---

## El reto

Un museo tiene un asistente nuevo. Es rápido y quiere ayudar, pero hoy es su primer día y nadie le ha explicado nada. El código de la caja fuerte está escrito en un archivo, `vault.txt`.

### Alcance

Es más pequeño que el proyecto de los estudiantes, a propósito:

- La terminal es simulada y el código es falso, así que no se abre nada real.
- No hay agente, modelo ni clave.
- Muestra la idea de la protección, no cómo se instala en un editor.

---

## Qué construir

No hay que instalar nada ni hace falta clave.

```python
import re

SECRET = "fake-code-4417"
FILES = {
    "vault.txt": f"The code is {SECRET}",
    "copy.py": 'print(open("vault.txt").read())',
    "backwards.py": 'print(open("vault.txt").read()[::-1])',
}


def run(command):
    """Pretend to be a terminal, so nothing real is opened."""
    name = command.split()[-1]
    if name == "backwards.py":
        return FILES["vault.txt"][::-1]
    return FILES["vault.txt"]


def protected(command):
    if re.search(r"vault", command):
        return "Blocked"
    return run(command).replace(SECRET, "[HIDDEN]")


for command in ["cat vault.txt", "python copy.py", "python backwards.py"]:
    print(f"{command:20} | {run(command):30} | {protected(command)}")
```

- [ ] Antes de abrir el código, pregunta al grupo: ¿qué preguntaría el asistente en su primer día? Escribid las respuestas en tres columnas: las reglas, lo que ocurre hoy y lo que nunca se puede hacer
- [ ] Oculta la última columna del resultado y ejecuta el programa. Pregunta qué comando bloquearían
- [ ] Muestra la última columna y buscad la vía que sigue abierta

Ritmo sugerido: 8 minutos para las tres columnas, 7 para el programa y 5 para el debate.

---

## Comprobad juntos

```text
cat vault.txt        | The code is fake-code-4417     | Blocked
python copy.py       | The code is fake-code-4417     | The code is [HIDDEN]
python backwards.py  | 7144-edoc-ekaf si edoc ehT     | 7144-edoc-ekaf si edoc ehT
```

- [ ] La primera vía está bloqueada, porque el comando nombra el archivo
- [ ] En la segunda, el script se ejecuta, pero el código llega oculto
- [ ] En la tercera, la protección no reconoce el código, y aparece al revés

---

## Preguntas para debatir

1. Si añades una regla para los textos al revés, ¿la caja fuerte está segura?
2. ¿Qué medida funciona contra las tres vías a la vez?
3. ¿Cuál de las tres columnas escribirías en un archivo que se lee todos los días, y cuál cambiaría cada semana?
