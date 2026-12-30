# Kelvia ticket triage

A command-line program that classifies the support tickets of Kelvia. It gives each one a category, a priority, a summary and a next action. Raquel, who leads support, reads the result.

## Commands

- Install: `uv sync`
- Classify the batch: `uv run main.py`
- Evaluate a prompt: `uv run evaluate.py triage_v2`
- Compare two versions: `uv run compare.py triage_v1 triage_v2`
- Write the reply drafts: `uv run replies.py`. It needs `output/triage.json`
- Before you finish: `uv run ruff check`, `uv run pyright` and `uv run pytest`. The three must pass

`main.py`, `evaluate.py`, `summary.py`, `replies.py` and `uv run pytest -m live` call the model and cost money. Ask the person before you run them.

## Never

- Open `.env`, or show or print a key. If a setting is missing, say its name and ask the person
- Write the text of a ticket, an email or a key in `logs/`
- Change a file of `tests/acceptance/` or `tests/fixed/`. If a test seems wrong, stop and explain why: a person decides
- Send a message to a customer. The program only writes drafts
- Change a case of `data/golden_set.json` or a file of `evals/` to improve a score. New cases come from a real failure, and a person decides their answer
- Make a commit or a push that the person hasn't asked for in this chat

## Read before you work

| If you are going to... | Read first |
| ---------------------- | ---------- |
| Change or add Python code | `.agents/rules/code.md` |
| Change a prompt, a case or an evaluation | `.agents/rules/prompts-and-evals.md` |
| Use a setting, the log or the data of a customer | `.agents/rules/secrets-and-data.md` |
| Change how `triage.py` works inside | `docs/triage-refactor/goal.md` |
| Change the reply drafts | `docs/reply-drafts/spec.md` and `docs/reply-drafts/tasks.md` |
| Know for whom this is, or why it's done like this | `memory-bank/product.md` and `memory-bank/stack.md` |
| Know what works or what is next | `memory-bank/status.md` and `memory-bank/plan.md` |

When you finish a task, update `memory-bank/status.md` and `memory-bank/plan.md` if something in them is no longer true. If the behavior changes, the spec is changed first.
