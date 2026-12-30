---
name: add-golden-case
description: Adds one case to the golden set of the triage, from a real ticket that was classified wrong. Use it when somebody brings a ticket with a wrong category or a wrong priority, or wants to evaluate the triage with a real failure. Don't use it to correct a prompt, to invent test tickets or to review a reply draft.
---

# Add a golden case

Turn one real failure into one case, with an answer that a person decided.

## Inputs

- The text of the ticket: from the chat.
- What the program answered: from the chat, or from `output/triage.json`.
- The right category and the right priority: **only from a person**. You never propose them, not even as an example.
- Who decided it, and when: from the chat.
- The type, `normal`, `edge` or `tricky`: propose one with a reason, and the person confirms it.

## Steps

1. Check that it's a real failure. If nobody can say what the program answered, stop.
2. Look for a similar case in `data/golden_set.json`. If there is one, show it and ask if the new one adds something.
3. Take out names, phone numbers, emails, addresses and order numbers. Don't change anything else: the tone and the mistakes are part of the case.
4. Show the text without personal data, and the categories and priorities that exist in `checks.py`. Ask for the inputs that are missing. **Stop and wait for the answers.**
5. Add the case at the end of `data/golden_set.json`, with the next ID.
6. Add its line to `data/golden_cases.md`.
7. Run `uv run pytest tests/test_golden_set.py`.

## Output

- One new object at the end of `data/golden_set.json`, with the same five fields as the others.
- One new line in `data/golden_cases.md`: ID, date, what the program answered, the right answer and who decided it.

End with this sentence: "The scores of `evals/` were made with the old cases. Evaluate again the versions that you want to compare. It costs one call for each case."

## Acceptance criteria

- The cases that were there haven't changed.
- The text doesn't have personal data, and it isn't in any file of `prompts/`.
- The answer is the one that the person gave, and `golden_cases.md` says who it was.
- `tests/test_golden_set.py` passes.

## If something goes wrong

- If the person answers "you decide", explain why you can't: a golden set with the opinion of a model only measures if two models agree. Leave the files as they were.
- If two people give different answers, don't add the case until they agree.
- If the test fails, show the error. Don't change the test or another case.
- Don't run `evaluate.py`: it costs money, and the person decides when.
