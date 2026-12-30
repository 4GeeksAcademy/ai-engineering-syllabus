# Suite de tests para el procesador de incidentes en Python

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

> 📌 Este proyecto continúa **Refuerza el procesador de incidentes**. Trabajarás en el mismo repositorio, en una rama nueva.

La semana pasada, alguien del equipo técnico de Kelvia cambió un carácter en el procesador de incidentes: un `<=` pasó a ser un `<`. El programa siguió funcionando, sin errores. Pero, desde ese día, todos los tickets con una puntuación de 1 se rechazaban como inválidos.

Los clientes más enfadados desaparecieron del informe y la media subió. Raquel, que dirige el equipo de soporte, lo celebró en la reunión mensual. Nadie se dio cuenta hasta que una tienda llamó para preguntar por qué nadie respondía a sus quejas.

> "No puedo comprobar cada número a mano cada vez que alguien toca el programa.
>
> Quiero algo que nos diga **en unos segundos** si sigue haciendo lo que debe: la validación, los archivos dañados, las alertas, el directorio de agentes y, por supuesto, los emails.
>
> Y no me digas que los tests pasan. **Enséñame que fallan** cuando el programa está mal."

### Lo que verá Raquel

Cuando todo está bien:

```text
.......................................                                  [100%]
39 passed in 0.55s
```

Cuando alguien vuelve a hacer el mismo cambio:

```text
.................................F.....                                  [100%]
=========================== short test summary info ============================
FAILED tests/test_validator.py::test_the_limits_of_the_score_are_valid[1] - AssertionError: assert ['invalid_score'] == []
1 failed, 38 passed in 0.44s
```

El número de tests y los nombres serán los tuyos. Lo que importa es la segunda sesión: una suite que nunca falla no protege a nadie.

---

## 🌱 Cómo iniciar el proyecto

1. Abre **tu** copia del repositorio del procesador de incidentes, en tu ordenador o en Codespaces. Si no terminaste el proyecto anterior, crea un repositorio desde la [plantilla python-hello](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) y copia los archivos de su [solución de referencia](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening/.learn/solution) y los de [`starter`](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening/starter).

2. Actualiza `main` y crea la rama de este proyecto. Si el Pull Request anterior sigue abierto, únelo antes a `main`:

   ```bash
   git switch main
   git pull
   git switch -c test/incident-processor
   ```

3. Instala las herramientas de testing. `--dev` significa que las necesitas para desarrollar, pero no para ejecutar el programa:

   ```bash
   uv add httpx pyyaml
   uv add --dev pytest pytest-asyncio
   ```

4. Añade esto al final de `pyproject.toml`. Así los tests pueden importar tus módulos desde la carpeta `tests`:

   ```toml
   [tool.pytest.ini_options]
   pythonpath = ["."]
   asyncio_default_fixture_loop_scope = "function"
   ```

5. Crea la carpeta `tests` con el archivo `test_validator.py`:

   ```python
   from validator import is_valid_agent_id


   def test_two_digits_are_valid():
       assert is_valid_agent_id("AGT-07")
   ```

   Si tu función tiene otro nombre, cámbialo aquí.

6. Ejecuta los tests. Ya tienes el primero:

   ```bash
   uv run pytest -q
   ```

   ```text
   .                                                                        [100%]
   1 passed in 0.02s
   ```

📗 Instrucciones detalladas: [Cómo comenzar un proyecto de programación](https://4geeks.com/es/lesson/como-comenzar-un-proyecto-de-codificacion)

---

## 💻 Qué debes hacer

| Archivo | Qué comprueba |
| ------- | ------------- |
| `tests/conftest.py` | Nada: tiene las fixtures que comparten los demás archivos |
| `tests/test_validator.py` | Cada motivo para rechazar un registro, y los límites |
| `tests/test_loader.py` | Las filas dañadas y los archivos que no se pueden usar |
| `tests/test_report.py` | Los conteos, la media y las alertas |
| `tests/test_fetcher.py` | Las respuestas y los timeouts del directorio de agentes |
| `tests/test_privacy.py` | Que ningún email aparece en ningún sitio |

Trabaja por etapas y ejecuta los tests después de cada una. Los nombres de esta página son los de la solución de referencia: usa los tuyos.

### Etapa 1: El validador

- [ ] En `conftest.py`, escribe una fixture `rules` con unas reglas pequeñas y una fixture `row` con una fila válida. Usa solo emails de `@example.com`
- [ ] Comprueba que la fila válida no tiene problemas
- [ ] Con `@pytest.mark.parametrize`, prueba los **8 motivos**. Cada caso cambia un campo de la fila válida y espera un motivo
- [ ] Prueba los límites: una puntuación de 1 y de 5 es válida, y de 0 y de 6 no

**Resultado esperado:** pasan al menos 13 tests.

### Etapa 2: Los archivos

- [ ] Escribe una fixture que crea un pequeño archivo CSV en `tmp_path` y devuelve su ruta
- [ ] Prueba las filas dañadas con `parametrize`: columnas que faltan, columnas que sobran y un carácter extraño. Para este último, escribe el archivo con `encoding="latin-1"` y una `ñ`
- [ ] Comprueba con `pytest.raises` que un archivo, una columna o una regla que falta lanza tu error. `match="status"` comprueba que el mensaje tiene esa palabra

**Resultado esperado:** los tests nuevos pasan y no hay archivos nuevos en tu repositorio.

### Etapa 3: El informe

- [ ] Prueba la media con 2 o 3 registros, para poder calcularla a mano. Incluye uno sin puntuación
- [ ] Prueba la media cuando ningún registro tiene puntuación
- [ ] Prueba las alertas justo en el límite y justo después

**Resultado esperado:** si cambias `<` por `<=` en las alertas, falla un test. Después deshaz el cambio.

### Etapa 4: El directorio de agentes, sin red

- [ ] Simula el directorio con `httpx.MockTransport`. Recibe una función que decide cada respuesta, y no se abre ninguna conexión:

  ```python
  def answer(request):
      if request.url.path.endswith("AGT-06"):
          raise httpx.ReadTimeout("Too slow", request=request)
      return httpx.Response(200, json={"agent_id": "AGT-01", "name": "Ana Ruiz", "team": "Returns"})


  def fake_client():
      return httpx.AsyncClient(base_url="http://test", transport=httpx.MockTransport(answer))
  ```

- [ ] Prueba una respuesta correcta. Un test asíncrono necesita `@pytest.mark.asyncio` y `async def`
- [ ] Comprueba que un agente con timeout no hace perder los demás, y que el orden no cambia
- [ ] Comprueba que los tickets de un agente sin respuesta van a `Unknown`

**Resultado esperado:** los tests pasan con `mock_api.py` apagado y tardan menos de 2 segundos.

### Etapa 5: Los emails

- [ ] Prueba el **programa completo** con un archivo pequeño que tenga una fila válida, una inválida y una dañada con un email en la primera columna. Busca `@` en la pantalla, en `output` y en `logs`

Esta fixture ejecuta `main()` en una carpeta temporal, así el test no toca tus archivos reales. `monkeypatch.setattr` sustituye un nombre de un módulo durante el test, y después lo restaura:

```python
@pytest.fixture
def run_program(tmp_path, monkeypatch):
    shutil.copytree(Path(main.__file__).parent / "config", tmp_path / "config")
    monkeypatch.setattr(main, "BASE", tmp_path)
    monkeypatch.setattr(main, "fetch_teams", lambda agent_ids, logger: {})

    def run(path):
        monkeypatch.setattr(sys, "argv", ["main.py", str(path)])
        return main.main()

    return run
```

- [ ] Lee lo que el programa mostró en la pantalla con la fixture `capsys`: `capsys.readouterr().out`
- [ ] Comprueba también que un archivo que no existe termina con el código `1`

**Resultado esperado:** pasa la suite completa.

### Etapa 6: Demuéstralo

- [ ] Haz commit de tu trabajo. Después, en `validator.py`, haz el cambio de la historia: en el rango de la puntuación, cambia el primer `<=` por `<`
- [ ] Ejecuta los tests y copia el fallo. Después deshaz el cambio con `git restore validator.py`
- [ ] Inventa **otro bug** en un módulo distinto y repítelo. Si no falla ningún test, has encontrado un caso que falta: escríbelo

**Resultado esperado:** los dos bugs hacen fallar al menos un test, y sin ellos pasan todos.

⚠️ **IMPORTANTE:** No cambies el programa para que pase un test, salvo que el test haya encontrado un bug real. Si ocurre, corrígelo en su propio commit y cuéntalo en el Pull Request.

⚠️ **IMPORTANTE:** Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba el código por ti. Esto es práctica para tu propio razonamiento.

> Nota: Un buen nombre te dice qué se rompió sin abrir el test: `test_the_limits_of_the_score_are_valid` es mejor que `test_score_2`.
>
> Nota: Escribe a mano el valor esperado. Si el test lo calcula con la misma fórmula que el programa, los dos pueden estar mal de la misma forma.
>
> Nota: Si un test necesita `mock_api.py` o tu archivo CSV real, puede fallar por motivos que no tienen que ver con el código.

---

## ✅ Qué vamos a evaluar

- [ ] Todos los tests pasan con `uv run pytest`, con `mock_api.py` apagado
- [ ] Los 8 motivos del validador están cubiertos con `parametrize`, y también los límites de la puntuación
- [ ] Las filas dañadas y los archivos que no se pueden usar tienen sus propios tests
- [ ] Las respuestas HTTP están simuladas, incluido un timeout
- [ ] Un test ejecuta el programa completo y comprueba que no hay emails
- [ ] Los tests solo escriben en `tmp_path`
- [ ] El Pull Request muestra que la suite falla con el bug de la historia y con otro más

---

## 📦 Cómo entregar

**Qué entregas:** la URL de tu Pull Request.

1. **Sube tu rama** `test/incident-processor` y abre un Pull Request hacia `main` en **tu** repositorio. En la descripción, incluye:
   - La salida de `uv run pytest -q` con todos los tests en verde
   - El fallo con el bug de la historia
   - El bug que inventaste y su fallo
2. **Comprueba que es público.** Abre la URL del Pull Request en una ventana privada del navegador. Si ves tus cambios, quien lo revise también podrá verlos.
3. **Entrégalo en 4Geeks.com.** En la página de este proyecto, pulsa el **botón de entrega** (icono del avión de papel), en la esquina inferior derecha, pega la URL, marca la casilla de confirmación y pulsa **Update assignment**.

---

Este y muchos otros proyectos son construidos por estudiantes como parte de los [Coding Bootcamps](https://4geeks.com/) de 4Geeks Academy. Encuentra más acerca de los [cursos](https://4geeks.com/es/comparar-programas) de [Ingeniería de IA](https://4geeks.com/es/programas-de-carrera/ingenieria-ia) y [Agentes y Automatizaciones con IA](https://4geeks.com/es/programas-de-carrera/agentes-y-automatizaciones-con-inteligencia-artificial).
