# Stack

The versions are in `pyproject.toml` and `uv.lock`. Here is only the reason of each decision.

| Decision | Why |
| -------- | --- |
| The `openai` library with the 4Geeks address | The model changes in `.env`, not in the code |
| `max_retries=0` in `client.py` | The program does its own attempts. This way, each call is in the log and in the cost |
| Pydantic for the answers | If the answer isn't valid, the error explains why, and it's sent to the model in the next attempt |
| 3 calls at the same time | It's faster than one by one, without reaching the limit of the key |
| One single call for each draft | If the answer isn't valid, a person writes the reply. Trying again costs more than it helps |
| Prompts in files with a version | Two versions can be compared, and the log says which one was used |
| Files instead of a database | One batch each time, and one person who uses it |
