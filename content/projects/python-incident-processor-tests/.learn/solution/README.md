# Test Suite for the Incident Processor in Python - Reference Solution

The suite tests the [reference solution of the previous project](../../../python-incident-processor-hardening/.learn/solution). The program doesn't change.

- [`tests/conftest.py`](./tests/conftest.py): fixtures `rules`, `row` and `write_csv`
- [`tests/test_validator.py`](./tests/test_validator.py): the 8 reasons and the limits
- [`tests/test_loader.py`](./tests/test_loader.py): damaged rows and files that can't be used
- [`tests/test_report.py`](./tests/test_report.py): counts, average and alerts
- [`tests/test_fetcher.py`](./tests/test_fetcher.py): simulated answers and timeouts
- [`tests/test_privacy.py`](./tests/test_privacy.py): the whole program, without emails

To run it, copy that solution, the files in its [`starter`](../../../python-incident-processor-hardening/starter) folder and `tests` to a project created from `python-hello`. Then add the pytest configuration of the project README and run:

```bash
uv add httpx pyyaml
uv add --dev pytest pytest-asyncio
uv run pytest -q
```

If ruff checks docstrings in the project, exclude the tests with `"tests/*" = ["D"]` in `[tool.ruff.lint.per-file-ignores]`. The name of a test already explains it.

## Bugs that this suite catches

Use this list to check a student's suite. Each change must make at least one test fail.

| Module | Change |
| ------ | ------ |
| `validator.py` | The first `<=` of the score range becomes `<`. **This is the bug of the story** |
| `validator.py` | The minimum length of the description uses `<=` |
| `validator.py` | An empty score is always a problem |
| `validator.py` | The clean record keeps the email |
| `loader.py` | The extra columns are not checked |
| `loader.py` | `errors="replace"` is deleted |
| `loader.py` | The ID of a damaged row is always shown |
| `report.py` | The alerts use `<=` or `>=` |
| `teams.py` | All the tickets are counted, not only the open ones |
| `fetcher.py` | Only `httpx.ConnectTimeout` is caught |
| `main.py` | An error ends with code 0 |

## Key decisions

- **`row` is always valid, and each test changes one thing.** If it fails, there is only one possible cause.
- **The expected values are written by hand**, with small data.
- **`httpx.MockTransport` replaces the network**, not `fetch_agent`. This way, the real code of the fetcher is tested.
- **The privacy test runs `main()`**, because an email can escape from any module.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| `ModuleNotFoundError: No module named 'validator'` | `pythonpath` is missing in `pyproject.toml` |
| `async def functions are not natively supported` | `@pytest.mark.asyncio` is missing |
| The bug of the story doesn't fail | The limits 1 and 5 are not tested |
| The suite takes several seconds | A test uses the real directory or waits for a real timeout |
| The tests change `output` | `main.BASE` was not replaced |
| All the tests pass with any change | The tests don't have an `assert`, or repeat the formula of the program |

## Reviewing a different solution

Accept `unittest.mock` instead of `monkeypatch`, `asyncio_mode = "auto"` instead of the marks, and any number of tests. Run the suite with the bug of the story and with two more from the table.
