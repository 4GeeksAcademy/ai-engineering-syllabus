# Your Team's Agent Toolkit - Reference Solution

It has all the files of the previous projects, and these ones are new or have changed:

| Stage | Files |
| ----- | ----- |
| 1 | [`check`](./.agents/skills/check/SKILL.md) |
| 2 | [`docs/toolkit/public-skill.md`](./docs/toolkit/public-skill.md), [`skills-lock.json`](./skills-lock.json) and a new rule in [`AGENTS.md`](./AGENTS.md) |
| 3 | [`write-spec`](./.agents/skills/write-spec/SKILL.md) and [`docs/drafts-export/spec.md`](./docs/drafts-export/spec.md) |
| 4 | [`add-golden-case`](./.agents/skills/add-golden-case/SKILL.md), [`data/golden_set.json`](./data/golden_set.json), [`data/golden_cases.md`](./data/golden_cases.md), [`tests/test_golden_set.py`](./tests/test_golden_set.py) and [`evals/`](./evals) |
| 5 | [`docs/toolkit/activation.md`](./docs/toolkit/activation.md) and [`memory-bank/`](./memory-bank) |

⚠️ It wasn't made with a real model. The scores of `evals/` come from a **simulated** one, and the table of `activation.md` is an example.

The public skill isn't copied here, because it belongs to another project. This command installs the version of `skills-lock.json`:

```bash
npx skills@1.13.1 install
```

To run the project, copy these files to one created from `python-hello`, complete `.env` and add the block of `pyproject.toml` of the [measured version](../../../support-ticket-triage-evals/README.md):

```bash
uv add openai python-dotenv pydantic
uv add --dev pytest pytest-asyncio ruff pyright
uv run pytest
```

`uv run pytest` passes 45 tests. There were 42: one test of the golden set is now three, and there is one more for the new case.

## Key decisions

- **`/check` only informs.** If it also fixed things, nobody would know what was wrong.
- **The public skill has a condition.** Its header allows any `git` command. The rule of `AGENTS.md` says what we don't want, but it isn't a lock.
- **`write-spec` stops after its questions.** A spec without questions has the decisions of the agent, and they look like the ones of the customer.
- **`add-golden-case` doesn't propose the answer, not even as an example.** If it says "I think that it's HIGH", many people will say "yes".
- **The test of the golden set has changed once, by hand.** Before, it asked for exactly 10 cases. Now it protects the first ten and lets others in.
- **Both versions were evaluated again.** With 10 cases against 11, `compare.py` says `11/10`.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The review of the public skill only says "it has many installations" | They read the page, not the `SKILL.md`. Ask which commands it runs |
| `write-spec` wrote the file without asking anything | The step doesn't say "stop and wait". Or they gave it Raquel's answers from the beginning |
| The golden case has the name or the phone number of the customer | The step that takes out the personal data is missing, and nobody read the diff |
| `golden_cases.md` says that the agent decided the answer | The main rule of the skill is missing. The case isn't valid until a person decides |
| The new case has the category `DELIVERY` | It isn't a mistake of the skill if a person chose it. Look at who decided it, and if it's the same as in `golden_cases.md` |
| `test_golden_set.py` doesn't check anything now | They deleted the test instead of changing it. The first ten cases need protection |
| Everything is "yes" at the first try, with requests that say the name of the skill | The requests were written to pass. Ask for the words that Raquel would use |
| `/check` activates alone | The line `disable-model-invocation: true` is missing, or there is a copy of the skill in another folder |

## Reviewing a different solution

Read the two skills with the checklist: one goal, declared inputs, structured output, acceptance criteria, and what to do when something goes wrong. Then look for the moment when each one stops and asks.

Another public skill, other questions and other requirements are fine. A failure in the activation table with its correction is better evidence than ten "yes".
