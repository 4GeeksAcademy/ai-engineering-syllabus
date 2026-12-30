---
name: check
description: Runs ruff, pyright and pytest, and reports the result without fixing anything. Only for when a person writes /check.
disable-model-invocation: true
---

# Check

Tell the person if the project is healthy. Don't change any file.

## Steps

1. Run these three commands. If one fails, run the others too:

   ```bash
   uv run ruff check
   uv run pyright
   uv run pytest
   ```

2. Answer only with this table and, below it, one line for each problem with its file and its line:

   | Check | Result |
   | ----- | ------ |
   | ruff | ok, or how many problems |
   | pyright | ok, or how many errors |
   | pytest | how many passed and how many failed |

## Limits

- Don't fix anything, and don't use `--fix`. The person decides what to do.
- Don't run `uv run pytest -m live`: it calls the model and costs money.
- If a command can't start, copy its error. Never write "ok" for something that didn't run.
