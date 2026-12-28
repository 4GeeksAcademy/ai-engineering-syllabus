# Support Ticket Triage with an LLM - Reference Solution

Four modules that cover every requirement in the project README:

- [`config.py`](./config.py): the settings, from `.env`
- [`client.py`](./client.py): the only module that talks to the model
- [`triage.py`](./triage.py): the rules of Kelvia and the cost
- [`main.py`](./main.py): the five tickets, the errors and the report

To run it, copy these files, with `data/` and [`.env.example`](./.env.example), to a project created from `python-hello`. Copy `.env.example` to `.env` and complete it:

```bash
uv add openai python-dotenv
uv run main.py
```

## Contract

The next two projects continue this one. Other names are valid, but these ideas have to be there.

| Name | What it is |
| ---- | ---------- |
| `load_settings()` | Returns `Settings`, or raises a `ValueError` with the names that are missing |
| `ask(client, model, system, user)` | Returns the text and the tokens |
| `cost(settings, answer)` | Dollars of one answer |

## Reasonable answers

The model can write other sentences. These are the category and the priority that follow from Kelvia's rules:

| Ticket | Category | Priority | Why |
| ------ | -------- | -------- | --- |
| `KLV-T01` | `DELIVERY` | `HIGH` | The party is tomorrow |
| `KLV-T02` | `RETURN` | `MEDIUM` | Something is wrong, but it can wait |
| `KLV-T03` | `BILLING` | `HIGH` | The customer has lost money |
| `KLV-T04` | `TECHNICAL` | `MEDIUM` | There is another way to buy |
| `KLV-T05` | `COMPLAINT` | `LOW` | The problem is solved: it's an opinion |

Don't lower the evaluation if a model chooses another priority. What matters is that the student noticed it.

## Key decisions

- **`max_retries=0`.** By default, the library repeats a failed call 2 times. A timeout of 30 seconds would become more than 90, and nobody would know why.
- **Only the timeout continues.** The next ticket can work. With a wrong key, a limit or a model that doesn't exist, the other tickets would fail too.
- **`field(repr=False)`** in the key, so it doesn't appear if somebody prints the settings.
- **`APIConnectionError` is an extra.** The project README doesn't ask for it.
- **Temperature 0.** The team needs the same decision for the same ticket. It reduces the changes, but it doesn't guarantee that there are none.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| A wrong key shows `request rejected (401)` | `APIStatusError` is before `AuthenticationError` |
| A timeout says that there is no connection | `APIConnectionError` is before `APITimeoutError`, which is a type of it |
| The forced timeout takes several seconds for each ticket | `max_retries=0` is missing |
| `KeyError: 'GEEKS_LLM_API_KEY'` | There is no `.env`, or `load_dotenv()` isn't called |
| The cost is a million times too big | It didn't divide by 1,000,000 |
| `except Exception` around everything | It hides the errors of the code itself. Ask for the specific ones |

## Reviewing a different solution

Accept other names, another division of the files and other messages. The base URL, the model and the prices must be settings, and the key can't be in the code or in the Git history. If it is, the student has to **delete that key and generate another one**: removing the line isn't enough.
