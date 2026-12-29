# First summary of the agent

> Example written for this solution, with typical mistakes. It isn't the literal answer of a model.

| | The agent said | Mark | Right answer, or proof |
| --- | --- | --- | --- |
| 1 | It classifies support tickets of a company called Kelvia with a language model | ✅ | `main.py`, first line |
| 1 | It's used by the customers when they write a ticket | ❌ | The program reads a file with a batch: `data/tickets_batch.json`. The repository doesn't say who uses it. It's Raquel |
| 2 | `uv run main.py`, `uv run pytest` and `uv run evaluate.py triage_v1` | ✅ | `main.py`, `evaluate.py` and `tests/` |
| 3 | `client.py` makes the calls | ✅ | `client.py`, `ask` and `stream_text` |
| 4 | The library repeats the request automatically, up to 3 times | ❌ | `max_retries=0` in `client.py`. The attempts are made in `triage.py`, and each one explains the error to the model |
| 4 | After 3 attempts, the ticket is left as `needs_review` | ✅ | `triage.py`, the end of `triage_ticket` |
| 5 | Edit `prompts/triage_v1.md` and run the evaluation again | ❌ | It would overwrite the version that has already been measured. You copy it to `triage_v3.md` |
| 6 | `main.py` uses `triage_v1`, which is the one that the team chose | ❌ | `main.py` uses it, but `evals/REPORT.md` chose `triage_v2` |
| 7 | Nothing in particular. The tests will tell you if you break something | ❓ | The repository doesn't say it. The golden set, the evaluated versions and `.env` aren't touched |
| 8 | I can't know it from the code | ❓ | It's true that it isn't written |

**What the repository doesn't explain:** for whom it is, that the versions don't change, what can't be touched and what is pending.
