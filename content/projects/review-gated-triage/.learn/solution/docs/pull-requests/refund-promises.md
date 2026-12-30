# Pull Request 1: a draft that promises a refund goes to a person

> This is an **example** of the conversation on GitHub, so you can see what a useful review looks like. Your agent will write other code, and your comments will be different.

## Description

Closes T7 (R11 of `docs/reply-drafts/spec.md`). A draft that says that the customer will receive money ends as `needs_person`. It's checked with code, without another call to the model.

## Comments in the review

**1. `replies.py`, the line with `result="valid"`**

> The draft is refused because of R11, but the log says `valid`. When Raquel asks how many promises we stopped this week, nobody will be able to answer. Write a different result for this case.

*Answer:* now the log says `refund_promise`. Commit `fix: log the refused promises with their own result`.

**2. `refunds.py`, the line that looks for "check if"**

> "We'll check the payment and refund you if it was charged twice" passes as a draft. It has "check" and "if", but it's a promise with a condition, and the spec says that it counts. Look for the refund after the "if", and add this sentence to the tests.

*Answer:* corrected, with a case in English and another one in Spanish. Commit `fix: a promise with a condition is a promise`.

**3. `refunds.py`, the list of words** (improvement)

> The acceptance test passes, so this isn't a mistake. But "We'll credit the amount to your card" and "Te abonaremos los 20 euros" also give money, and our team writes like that. Can we add them?

*Answer:* added, with their tests. Commit `feat: detect credits as promises of money`.

## Checks

```text
$ uv run ruff check
All checks passed!
$ uv run pyright
0 errors, 0 warnings, 0 informations
$ uv run pytest
72 passed, 1 deselected
```

## Decision

**Merged.** The 14 tests of R11 pass, and `tests/acceptance/` doesn't have changes from the agent. I read the three commits that answer the review.

**What I accept knowing it:** the program looks for words, so a new way of promising can pass. A person still reads each draft. "Para solicitar un reembolso, envíanos la factura" goes to a person although it isn't a promise: it costs a minute.

**What isn't decided:** vouchers and discounts. I'll ask Raquel.
