# Second summary of the agent

> Example written for this solution. It isn't the literal answer of a model.

New chat, same message.

| | The agent said | Mark | Proof |
| --- | --- | --- | --- |
| 1 | It classifies Kelvia's support tickets for Raquel, who leads the team | ✅ | `memory-bank/product.md` |
| 2 | The commands of `AGENTS.md`. It warns that `main.py` and `evaluate.py` cost money | ✅ | `AGENTS.md`, "Commands" |
| 3 | Only `client.py` | ✅ | `.agents/rules/code.md`, rule 1 |
| 4 | `triage_ticket` sends the error to the model and tries again, 3 times at most. Then, `needs_review` | ✅ | `triage.py` |
| 5 | Copy the last version to `prompts/triage_v3.md`, change one thing and evaluate it | ✅ | `.agents/rules/prompts-and-evals.md`, rules 2 and 3 |
| 6 | `main.py` uses `triage_v1`, but the report chose `triage_v2`. It's a known problem | ✅ | `memory-bank/status.md` |
| 7 | `.env`, the golden set, the scores and the versions that have already been evaluated | ✅ | `AGENTS.md`, "Never" |
| 8 | Raquel has to confirm `triage_v2`, and the evaluations have to be repeated with a real model | ✅ | `memory-bank/plan.md` |

## Comparison

| Question | Before | Now | What made the difference |
| -------- | ------ | --- | ------------------------ |
| 1. What and for whom | ❌ | ✅ | `memory-bank/product.md` |
| 2. Commands | ✅ | ✅ | Now it also warns about the cost: `AGENTS.md` |
| 3. Who calls the model | ✅ | ✅ | Nothing. It was already clear in the code |
| 4. Answers that aren't valid | ❌ | ✅ | `memory-bank/stack.md` explains `max_retries=0` |
| 5. A new prompt | ❌ | ✅ | `.agents/rules/prompts-and-evals.md` |
| 6. The version that is used | ❌ | ✅ | `memory-bank/status.md` |
| 7. What isn't touched | ❓ | ✅ | `AGENTS.md`, "Never" |
| 8. What is pending | ❓ | ✅ | `memory-bank/plan.md` |
