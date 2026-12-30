# Pull Request 2: `triage_ticket` only decides if there is another attempt

> This is an **example**, like the first one.

## Description

- **Part 1:** the Pull Request of the refund promises, already merged: `https://github.com/<your-user>/<your-repository>/pull/<number>`
- **Goal:** [`docs/triage-refactor/goal.md`](../triage-refactor/goal.md)

| Before | Now |
| ------ | --- |
| `triage_ticket` did seven things | `try_once` makes a call, measures it and writes the log. `correction` prepares the message for the next attempt. `triage_ticket` decides |
| The totals were added up in two places | They're added up once, at the end, from the list of attempts |

```text
$ git diff main --stat -- tests/
$ uv run ruff check
All checks passed!
$ uv run pyright
0 errors, 0 warnings, 0 informations
$ uv run pytest
83 passed, 1 deselected
```

The first command doesn't show anything: the tests are the ones of `main`.

## Comments in the review

**1. `triage.py`, `try_once`, the part of `APITimeoutError`**

> I looked for the time of a call without an answer, because it's easy to lose it here. It's in the `Attempt`, so it's still in the total. `test_the_cost_and_the_time_are_the_sum_of_all_the_attempts` agrees. Accepted.

**2. `triage.py`, `correction`** (improvement)

> It returns an empty list after a timeout, and I needed a while to understand why: there is no answer to correct. Say it in the description of the function, or make it clear with the condition.

*Answer:* the first line is now `if attempt.error is None`. Commit `refactor: make clear when there is nothing to correct`.

## Decision

**It can be merged.** The behavior is the same, and the proof is a suite that existed before the change. `replies.py` still repeats part of this code: we know it, and it isn't in this goal.
