# From Business Request to Tested Feature - Reference Solution

It has all the files of the previous projects, and these ones are new or have changed:

| Stage | Files |
| ----- | ----- |
| 1 | [`docs/reply-drafts/note.md`](./docs/reply-drafts/note.md) |
| 2 | [`spec.md`](./docs/reply-drafts/spec.md), [`plan.md`](./docs/reply-drafts/plan.md) and [`tasks.md`](./docs/reply-drafts/tasks.md) |
| 3 | [`tests/acceptance/test_reply_drafts.py`](./tests/acceptance/test_reply_drafts.py): 13 tests. Also `ReplyDraft` and `DraftResult`, in [`models.py`](./models.py) |
| 4 | [`replies.py`](./replies.py) and [`prompts/reply_v1.md`](./prompts/reply_v1.md) |
| 5 | [`docs/reply-drafts/review.md`](./docs/reply-drafts/review.md), [`AGENTS.md`](./AGENTS.md) and [`memory-bank/`](./memory-bank) |

⚠️ It was run with a **simulated model**. The drafts of `review.md`, the costs and the times are examples, and two drafts are wrong on purpose.

To run it, copy these files to a project created from `python-hello`, complete `.env` and add the block of `pyproject.toml` of the [measured version](../../../support-ticket-triage-evals/README.md):

```bash
uv add openai python-dotenv pydantic
uv add --dev pytest pytest-asyncio ruff pyright
uv run pytest
uv run main.py
uv run replies.py
```

`uv run pytest` passes 42 tests: the 29 of before and 13 new ones. With only the signatures of `replies.py`, the 13 new ones fail and the 29 pass.

## Key decisions

- **The program can't send anything.** It isn't a rule for the agent: there is no code that sends.
- **One call for each draft.** If the answer isn't valid, there's already a person who can write.
- **A ticket never disappears.** If it isn't in the triage, it appears as `needs_person`. The first version forgot it without saying anything, and a test found it.
- **The tests check what is ours**: the order, the errors, the log and the file. No test says that the text is good. For that, there's `review.md`.
- **R10 doesn't have a test, and the spec says so.** It depends on the model, so a person checks it.
- **R11 is pending on purpose.** It's in the spec, in the tasks and in the known problems, so the next person finds it.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The note says that it saves 5 hours a day | It counts all the time of today. A person still reads the drafts, and some don't help |
| The spec says "fast" or "natural" | They copied the message. Raquel's answers have the number or the example |
| The tests fail with `ImportError` | The signatures are missing. That failure doesn't say anything about the behavior |
| The tests pass before the code exists | They check the simulated model, not the program |
| One commit with the tests and the code | Nobody can know if the tests came first. Ask them to explain it, and to do it separately in the next task |
| `git diff` shows changes in `tests/acceptance/` after its commit | The agent adapted the exam. If the test was wrong, there must be a separate commit of the student that explains it |
| T7 is done | It's good work, but outside the scope. Ask them to take it to another branch: the next project begins there |
| The key or the text of a ticket is in the log | The rule of `secrets-and-data.md` wasn't read |

## Reviewing a different solution

Follow the history: the note, the spec, tests in red, code. Then choose two requirements and look for their test. Another structure, other names and other limits are fine if they are in the spec.

In `review.md`, a low score isn't a bad result. "All perfect" with 8 real drafts is less credible than two "no" with their reason.
