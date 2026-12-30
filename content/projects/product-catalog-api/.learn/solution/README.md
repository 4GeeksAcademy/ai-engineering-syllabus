# Product Catalog API - Reference Solution

| Stage | Files |
| ----- | ----- |
| 1 | [`docs/spec.md`](./docs/spec.md) and [`AGENTS.md`](./AGENTS.md) |
| 2 and 3 | [`main.py`](./main.py) and [`models.py`](./models.py) |
| 4 and 5 | [`llm.py`](./llm.py), [`config.py`](./config.py), [`prompts/suggestion_v1.md`](./prompts/suggestion_v1.md) and the endpoint `enrich` |
| 6 | [`docs/review.md`](./docs/review.md) |

`load_products.py`, `data/`, `tests/` and `.env.example` are the ones that the student downloads.

⚠️ It hasn't been tried with a real model. It was run with a simulated one, and `docs/review.md` is an example.

To run it, copy these files to a project created from `python-hello`, complete `.env` and run:

```bash
uv add fastapi uvicorn openai python-dotenv
uv add --dev pytest httpx2 ruff pyright
uv run pytest
uv run uvicorn main:app --reload
```

`uv run pytest` passes 28 tests, without a key.

## Key decisions

- **The cost of the supplier has its own model.** `Product` is what is saved and `ProductOut` is what comes out. It isn't enough to remember not to return it.
- **A suggestion isn't part of the product.** It has its own `id` and its `product_id`. This way, the text of the supplier is never lost, and in the future somebody can accept one suggestion and not another.
- **`ask_model` only calls, and `suggest` checks.** The tests replace the first one, so the validation is also tested.
- **`502`, and not `500`.** `500` means that our program is broken. `502` says that another service, on which we depend, didn't give a good answer.
- **One call for each request.** If the answer isn't valid, the person decides if they pay for another one.
- **Missing settings give `500`, with the names in the terminal.** It's a mistake of whoever starts the server, not of the person who uses the API.
- **Everything is in the main folder.** There are four files with a clear job. More folders would be more than this version needs.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| `supplier_cost` comes out in one endpoint | One `response_model` is missing. Look at the three answers at `/docs` |
| The products disappear when they save a file | It isn't a mistake: `--reload` starts the server again, and the data is in memory |
| `enrich` answers `500` when the model writes a text | `suggest` doesn't catch the `ValidationError` |
| `enrich` always answers `502` | The name of the model or the key is wrong. The type of the error is in the terminal |
| A product that doesn't exist spends a call | The model is called before the product is looked for |
| The suggestion replaces the description of the product | They joined the two things. The original text is lost |
| There is a database, a folder `services/` or a login | The agent added it and nobody said no. Ask which requirement it comes from |
| All the suggestions are "perfect" | They looked at the form and not at the text. Ask about Vase and Mirror R60 |

## Reviewing a different solution

1. Read the spec, and check that there isn't anything in the code that it doesn't ask for.
2. Start the server and do this tour at `/docs`: create a product, ask for it, ask for the 99, and create one with the price 0.
3. Look for `supplier_cost` in the answers.
4. Copy the files of `starter/tests/` again and run them, in case somebody has changed them.
5. Read `docs/review.md`: does it say something concrete about the products with little information, and about the one with instructions?

Other names, other categories and another way of keeping the data in memory are fine. An `HTTPException` in `llm.py` also works, but then that module knows about HTTP without needing it.
