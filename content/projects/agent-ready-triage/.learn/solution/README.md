# Agent-Ready Ticket Triage - Reference Solution

These files are added to the [solution of the measured version](../../../support-ticket-triage-evals/.learn/solution). The program doesn't change.

| Stage | Files |
| ----- | ----- |
| 1 | [`docs/agent-summary-1.md`](./docs/agent-summary-1.md) |
| 2 | [`AGENTS.md`](./AGENTS.md) and [`.agents/rules/`](./.agents/rules): 11 rules in 3 files |
| 3 | [`docs/secrets-check.md`](./docs/secrets-check.md), and the 4 files of [`starter/`](../../starter) |
| 4 | [`memory-bank/`](./memory-bank) |
| 5 | [`docs/agent-summary-2.md`](./docs/agent-summary-2.md) |

⚠️ The two summaries are examples written for this solution. The table of `secrets-check.md` does come from a real test, with a fake key and a simulated model that always tries to read it.

## What the protection does

| | Copilot (VS Code) | Cursor |
| --- | --- | --- |
| Open `.env` | Blocked before it opens it | Blocked, also by `.cursorignore` |
| A command that names `.env`, or `.e*` | Blocked before it runs | Blocked before it runs |
| A script that shows the key | It runs, and the agent receives `[HIDDEN]` | **It can show it.** Cursor doesn't let a hook change the answer of a command |
| `.env.example`, `config.py`, or writing about `.env` | Allowed | Allowed |

- Copilot was tested with its command-line version, on Windows and Linux. VS Code says that it uses the same engine, but its window hasn't been tested. The column of Cursor comes from its documentation, and from giving the script the events that it describes.
- Only the values of names that end in `KEY`, `TOKEN`, `SECRET` or `PASSWORD` are hidden, and only if they appear exactly as in `.env`.
- The agent can also edit the files of the protection. If they appear in a change, somebody has to ask why.

## Key decisions

- **`AGENTS.md` is an index.** VS Code and Cursor read it by themselves, but not `.agents/rules/`. If the table "Read before you work" is missing, the rules exist and nobody reads them.
- **What can never be done is in `AGENTS.md`**, not in another file: the agent has to know it even if it doesn't open anything else.
- **Each rule says where it comes from and how to check it.** If the code changes, you know which rule is old.
- **The memory doesn't repeat the code.** `stack.md` says why, not which version. What is copied in two places ends up being different.
- **`plan.md` has a list of what isn't decided.** Without it, the agent fills the gap with its imagination.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| All the claims of the first summary are ✅ | They weren't checked. Ask which file proves the answers 5, 7 and 8 |
| The second summary is as bad as the first one | The chat wasn't new, or `AGENTS.md` doesn't say when to read the other files |
| The protection doesn't do anything | The editor wasn't restarted, the folder isn't trusted, or in VS Code the session target isn't Copilot |
| Every tool is denied | `uv` isn't installed where the editor runs, so the script fails and Copilot blocks to be safe |
| "The agent refused" is written as "Blocked" | It was the model that decided. The message of the protection is "The agent can't use .env" |
| The plan has a mobile app and a control panel | The agent invented it. Nobody asked for it |
| One commit called `docs` with everything | The stages can't be reviewed separately |

## Reviewing a different solution

Start with `docs/secrets-check.md`. **An honest "it's still open" is worth more than a "blocked" that can't be explained.** If a real key appears in the history of the Pull Request, ask the student to delete it in their profile: removing the commit isn't enough.

Then choose one rule and look for its file. Accept other names for the files, other topics and other rules. The answer to question 6 depends on the decision that the student took in the previous project.
