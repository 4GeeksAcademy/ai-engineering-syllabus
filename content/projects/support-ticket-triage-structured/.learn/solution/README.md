# Structured Ticket Triage with Pydantic - Reference Solution

This version continues the Support Ticket Triage. It has seven modules and two prompts:

- [`config.py`](./config.py): the same as before
- [`client.py`](./client.py): `AsyncOpenAI` and the cost
- [`models.py`](./models.py): `Ticket`, `TicketTriage` and `TriageResult`
- [`prompt_files.py`](./prompt_files.py): reads a prompt by its version
- [`call_log.py`](./call_log.py): one line for each call
- [`triage.py`](./triage.py): validation, attempts and batch
- [`main.py`](./main.py): report and result
- [`prompts/`](./prompts): `triage_v1.md` and `retry_v1.md`

To run it, copy these files, with `data/` and [`.env.example`](./.env.example), to a project created from `python-hello`. Copy `.env.example` to `.env` and complete it:

```bash
uv add openai python-dotenv pydantic
uv run main.py
```

## Contract

The next project measures this code. Other names are valid, but these pieces have to be there.

| Name | What it is |
| ---- | ---------- |
| `load_prompt(version)` | Returns the version and the text |
| `read_answer(text)` | Returns a `TicketTriage`, or raises a `ValidationError` |
| `triage_batch(client, settings, prompt, tickets)` | Returns one `TriageResult` for each ticket, in the same order |
| `output/triage.json` | A list with `ticket_id`, `status`, `triage`, `attempts`, `cost` and `seconds` |

## Expected results

| Value | Reference |
| ----- | --------- |
| Tickets | 8, in order, all of them `valid` |
| Attempts | Between 8 and 24. With a good prompt, 8 to 10 |
| Lines that a run adds to the log | The same number as the attempts |
| Calls at the same time | 3 at most |

These are the category and the priority that follow from Kelvia's rules. The model can choose others, and the next project measures it:

| Ticket | Category | Priority |
| ------ | -------- | -------- |
| `KLV-B01` | `DELIVERY` | `HIGH` |
| `KLV-B02` | `RETURN` | `LOW` |
| `KLV-B03` | `BILLING` | `LOW` |
| `KLV-B04` | `TECHNICAL` | `HIGH` |
| `KLV-B05` | `DELIVERY` | `MEDIUM` |
| `KLV-B06` | `RETURN` | `MEDIUM` |
| `KLV-B07` | `TECHNICAL` | `MEDIUM` |
| `KLV-B08` | `COMPLAINT` | `MEDIUM` |

## Key decisions

- **The model sees its own mistake.** The second call has its answer and the error of Pydantic. If the same question were sent again with temperature 0, the answer would probably be the same.
- **`replace("{error}", ...)` and not `format`.** The prompts have JSON with braces, and `format` would try to fill them.
- **The semaphore covers the complete ticket**, with its attempts. That's why there are never more than 3 calls.
- **A failed attempt is paid**, so it's in the cost of the ticket.
- **`return_exceptions=True`** lets the calls that already started finish, and then the error is raised. With a normal `gather`, the program stops in the middle of other calls, and Python sometimes shows a `RuntimeWarning` after the message.
- **`status` is separate from `triage`.** A ticket that isn't valid is a normal result, not an error of the program.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The 3 attempts give the same wrong answer | The conversation doesn't include the error |
| `KeyError: '"category"'` | It used `format` with a prompt that has braces |
| One bad ticket stops the batch | The `ValidationError` isn't handled inside each ticket |
| There are 8 calls at the same time | There is one semaphore for each ticket, or none |
| It takes the same as one by one | `await` inside a loop, or `OpenAI` instead of `AsyncOpenAI` |
| `RuntimeWarning: coroutine ... was never awaited`, only sometimes, with a wrong key | A normal `gather` stopped while other calls were starting. It's not a mistake of the student: accept it |
| The log has 8 lines and there were 9 attempts | It only logs the valid answers |
| The text of the ticket is in the log | It logs the messages, or the complete error, which includes the answer |

## Reviewing a different solution

Accept a `TaskGroup`, another way to find the JSON and other names. These things are fixed: Pydantic validates, there are 3 attempts at most, all the instructions are in `prompts/`, and the version is in the log.
