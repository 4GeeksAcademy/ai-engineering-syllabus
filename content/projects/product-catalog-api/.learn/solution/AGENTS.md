# Trastero catalogue

An API with FastAPI that saves the products of the suppliers and asks a language model for suggestions.

## Commands

- Start the server: `uv run uvicorn main:app --reload`
- Load the 10 products: `uv run load_products.py`, with the server running
- Before you finish: `uv run ruff check`, `uv run pyright` and `uv run pytest`. The three must pass

`POST /products/{product_id}/enrich` calls the model and costs money. Ask the person before you use it. The tests don't call it.

## Where things are

| File | What it has |
| ---- | ----------- |
| `docs/spec.md` | What the API has to do. Read it before you change anything |
| `main.py` | The endpoints, and the two lists in memory |
| `models.py` | What comes in and what comes out |
| `llm.py` | The only call to the model |

## Never

- Open `.env`, or show or print a key
- Return `supplier_cost` in an answer. Each endpoint says which model comes out
- Change a file of `tests/`. If a test seems wrong, stop and explain why: a person decides
- Add something that isn't in the spec: a database, users, more endpoints or more folders
- Make a commit or a push that the person hasn't asked for in this chat
