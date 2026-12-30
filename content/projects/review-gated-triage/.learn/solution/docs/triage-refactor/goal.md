# Goal: a `triage_ticket` that can be read in one go

**Today:** one function prepares the messages, calls the model, measures the time, calculates the cost, writes the log, validates the answer and decides if it tries again. To change one thing, you have to read all of them.

**What we want:** `triage_ticket` only decides if there is another attempt. Measuring, calculating the cost and writing the log are in another place. The program does exactly the same as before.

## It's finished when

| Criterion | How it's checked |
| --------- | ---------------- |
| The behavior is the same | `uv run pytest tests/fixed` passes |
| Nobody has changed what measures the result | `git diff main --stat -- tests/` doesn't show anything |
| The rest of the program doesn't notice | `triage_ticket`, `triage_batch` and `read_answer` have the same name, parameters and result |
| The change is small | `triage.py` is the only Python file in the diff |
| `triage_ticket` can be read in one go | It doesn't call `perf_counter`, `cost` or `log_call` |
| The quality is the same | `uv run ruff check`, `uv run pyright` and `uv run pytest` pass |

## Limits

- `replies.py` has similar code, and it stays as it is. The acceptance tests of the drafts replace `replies.ask` and `replies.log_call`: if they moved, the tests would fail although the program worked.
- No new features and no new libraries.
- After 3 tries with the suite in red, the agent stops and explains what it doesn't understand. It never changes the suite.
