# Concurrent Agent Fetcher in Python - Reference Solution

Three modules that cover every requirement in the project README, using only functions, dataclasses, type hints and `asyncio`:

- [`models.py`](./models.py): `FetchResult`
- [`fetcher.py`](./fetcher.py): one agent, one by one, and up to five at the same time
- [`main.py`](./main.py): times and report

To run it, copy these files and [`mock_api.py`](../../mock_api.py) to a project created from `python-hello`. Start the directory in one terminal and the program in another:

```bash
uv add httpx
uv run mock_api.py
```

```bash
uv run main.py
```

## Contract

Other projects use this fetcher. Don't change these names.

| Name | What it is |
| ---- | ---------- |
| `FetchResult` | `agent_id`, `name`, `team`, `seconds`, `timed_out`. After a timeout, `name` and `team` are `None` |
| `fetch_agent(client, agent_id)` | Returns one `FetchResult` |
| `fetch_all(client, agent_ids, limit=5)` | Returns the results in the same order as the IDs |
| `GET /agents/AGT-01` | Returns `agent_id`, `name` and `team` |

## Expected results

| Value | Reference |
| ----- | --------- |
| Without an answer | `AGT-06`, `AGT-13` and `AGT-18`. They take 4 seconds |
| One by one, without a timeout | About 18 s |
| One by one, with a timeout | About 12 s |
| Up to 5 at the same time | 3 to 4 s |

Evaluate the comparison, not the seconds: the concurrent version must be at least 2 times faster.

## Key decisions

- **The timeout is handled inside `fetch_agent`.** If it were around `gather`, one slow agent would lose the other 19 answers.
- **The semaphore is created inside `fetch_all`**, and all the tasks share it. One semaphore per task would limit nothing.
- **`gather` keeps the order**, so the report doesn't need to be sorted.
- **`try/except` is given to the students**, because handling errors is outside the scope of this project.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| Both ways take the same | `await fetch_agent(...)` inside a loop |
| None of the 20 agents answers, or `ConnectError` | `mock_api.py` is not running |
| `ReadTimeout` in the terminal | The `try/except` is missing |
| It takes about 2 seconds, not 3 or 4 | There is no limit, so the 20 requests leave at the same time |
| `coroutine was never awaited` | An `await` is missing before `gather` or `client.get` |

## Reviewing a different solution

Accept `asyncio.create_task`, a `TaskGroup` or `asyncio.timeout` instead of the timeout of httpx. The names of the contract and the limit of 5 are fixed.
