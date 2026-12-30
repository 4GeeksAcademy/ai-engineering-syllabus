# Review-Gated Triage - Reference Solution

It has all the files of the previous projects, and these ones are new or have changed:

| Stage | Files |
| ----- | ----- |
| 1 | R11 in [`docs/reply-drafts/spec.md`](./docs/reply-drafts/spec.md), with [`plan.md`](./docs/reply-drafts/plan.md) and [`tasks.md`](./docs/reply-drafts/tasks.md) |
| 2 | [`tests/acceptance/test_refund_promises.py`](./tests/acceptance/test_refund_promises.py) (given), [`refunds.py`](./refunds.py) and [`replies.py`](./replies.py) |
| 3 and 4 | [`tests/test_refunds.py`](./tests/test_refunds.py) and [`docs/pull-requests/refund-promises.md`](./docs/pull-requests/refund-promises.md) |
| 5 | [`tests/fixed/test_triage_calls.py`](./tests/fixed/test_triage_calls.py) (given) and a new rule in [`AGENTS.md`](./AGENTS.md) |
| 6 | [`docs/triage-refactor/goal.md`](./docs/triage-refactor/goal.md) and [`triage.py`](./triage.py) |
| 7 | [`docs/pull-requests/triage-refactor.md`](./docs/pull-requests/triage-refactor.md) and [`memory-bank/`](./memory-bank) |

⚠️ The two files of `docs/pull-requests/` are examples of what the student writes **on GitHub**. The student doesn't have to create them.

To run the project, copy these files to one created from `python-hello`, complete `.env` and add the block of `pyproject.toml` of the [measured version](../../../support-ticket-triage-evals/README.md):

```bash
uv add openai python-dotenv pydantic
uv add --dev pytest pytest-asyncio ruff pyright
uv run pytest
```

`uv run pytest` passes 83 tests. There were 45: 14 are the acceptance tests of R11, 11 are the fixed suite, and the others came up in the review.

## Key decisions

- **R11 was made precise before delegating it.** "Promises a refund" isn't enough: the agent would have decided what happens with "we'll refund you if...".
- **R11 is checked with code.** It costs nothing, it always gives the same answer, and it can be tested. Another call to the model could also be wrong.
- **In doubt, a person decides.** Some drafts that aren't promises go to a person. It's the cheap mistake.
- **The suite was in `main` before the refactor.** That's why `git diff main --stat -- tests/` proves something.
- **The suite looks at the program from outside:** a simulated client, the results and the log. It passes with the old `triage.py` and with the new one, however it's divided.
- **`replies.py` still repeats part of the code.** Its acceptance tests replace names of that module. It's another goal, with another suite.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The 7 promises pass, but texts such as "You asked for a refund" also go to a person | It looks for the word "refund" and nothing else |
| It works in English and not in Spanish | The spec only had examples in one language |
| `refunds.py` has the exact sentences of the test | The agent wrote code for the test, not for the requirement. Try 3 sentences that aren't there |
| The comments say "OK", "good job" or "why?" | They don't say the line, the consequence and what is asked. Ask which problem would have reached Raquel |
| All the comments are answered in one commit called "fixes" | It isn't possible to know which change answers which comment |
| `tests/fixed/` appears in the diff of part 2 | The suite was added in the branch, or the agent changed it. In the second case, the refactor isn't proved |
| The acceptance tests of the drafts fail in part 2 | The refactor touched `replies.py`. It's out of the goal |
| `triage_ticket` is short, but there is a new function of 60 lines | The problem has only changed its name. Read the goal again |

## Reviewing a different solution

1. Open the Pull Request of part 1, from the link in the description of part 2. Look for **3 comments on lines** and for the commits that answer them.
2. Read the decision note: does it say what is accepted knowing that it isn't perfect?
3. In part 2, look at the list of files: `triage.py`, `docs/` and `memory-bank/`. If there is something of `tests/`, ask why.
4. Run the two suites that are given in the `starter/` folder.

Another way of dividing `triage_ticket` is fine: a class, two functions or four. If the first result of the agent was good, a comment that explains **with evidence** why it's accepted is worth the same as one that finds a mistake.
