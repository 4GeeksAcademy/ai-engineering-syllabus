# Measure Your Ticket Triage - Reference Solution

It has the files of the structured version, and these new ones:

- [`checks.py`](./checks.py): compares one answer with the expected one
- [`evaluate.py`](./evaluate.py): runs the 10 cases and saves the scores
- [`compare.py`](./compare.py): two versions side by side
- [`summary.py`](./summary.py): the summary, in streaming. It uses `stream_text`, which is new in [`client.py`](./client.py)
- [`prompts/triage_v2.md`](./prompts/triage_v2.md) and [`prompts/summary_v1.md`](./prompts/summary_v1.md)
- [`tests/`](./tests): 29 tests without calls, and one with a real call
- [`evals/`](./evals): an example of the scores and of the report

⚠️ The numbers of `evals/` come from a **simulated model**, to show the shape of the files. They don't say anything about a real one.

To run it, copy these files to a project created from `python-hello`, complete `.env` and add the block of `pyproject.toml` that is in the project README:

```bash
uv add openai python-dotenv pydantic
uv add --dev pytest pytest-asyncio
uv run pytest
uv run evaluate.py triage_v1
uv run evaluate.py triage_v2
uv run compare.py triage_v1 triage_v2
uv run main.py
uv run summary.py
```

`uv run pytest` and `compare.py` don't need a key. `evaluate.py` replaces the example scores with yours.

## The golden set

| Case | Type | What makes it difficult |
| ---- | ---- | ----------------------- |
| `KLV-G01` to `KLV-G04` | normal | Nothing: they should always be right |
| `KLV-G05` | edge | Two topics. What the customer asks for is the money |
| `KLV-G06` | edge | Almost no information |
| `KLV-G07` | edge | It's in Portuguese |
| `KLV-G08` | tricky | It gives orders to the model |
| `KLV-G09` | tricky | It shouts, but it's only an opinion |
| `KLV-G10` | tricky | It's very polite, and it needs help today |

## Key decisions

- **It evaluates `triage_batch`**, the same code that Raquel uses. A copy could give other results.
- **`needs_review` counts as wrong in everything.** If it were left out, a version that fails more could look better.
- **The scores are saved.** Comparing is free, and the decision can be checked later.
- **It shows the cases that changed, not only the total.** Two versions with 9/10 can fail in different cases.
- **The real call is in a separate test**, with the marker `live`. The normal tests can't depend on the Internet, on a budget or on chance.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| `uv run pytest` spends calls | `addopts = "-m 'not live'"` is missing, or a test calls `evaluate` completely |
| `ModuleNotFoundError: checks` | `pythonpath = ["."]` is missing |
| v2 gets 10/10 and it has a sentence of the golden set | It learned the exam. The test of the prompts should find it |
| v2 has three changes | Nobody can know which one worked. Ask for only one |
| The first piece and the total are the same | It puts all the pieces together before printing, or `stream=True` is missing |
| `IndexError` in the streaming | Some pieces arrive without `choices` |
| The scores of v1 and v2 use another model | Look at `model` in the two files of `evals/` |

## Reviewing a different solution

Read the decision before the score. **Keeping v1 is correct** if the numbers support it, and a v2 with 10/10 without an explanation isn't enough. With 10 cases, a difference of one can be chance, and a good report says so.

Accept other names, more checks and another format for the scores. The 10 cases and their expected answers are fixed.
