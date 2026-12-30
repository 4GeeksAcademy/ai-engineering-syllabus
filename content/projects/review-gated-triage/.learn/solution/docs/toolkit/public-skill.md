# The public skill

## What we were looking for

Commits with the same format in the whole team. `AGENTS.md` doesn't explain it, and each person does it in a different way.

## Candidates

I read the three complete, from [github/awesome-copilot](https://github.com/github/awesome-copilot), on 30 December 2026.

| Question | `pytest-coverage` | `conventional-commit` | `git-commit` |
| -------- | ----------------- | --------------------- | ------------ |
| What does it do? | Adds tests until every line is covered | Writes the message and makes the commit | Separates the changes, writes the message and makes the commit |
| Which commands does it run? | `pytest --cov` | `git add` and `git commit`, "no confirmation needed" | `git`, and its header allows all of its commands |
| Which files does it change? | `tests/`, and it creates `cov_annotate/` | None, but it makes commits | None, but it makes commits |
| Does it use the Internet or send data? | No | No | No. It says not to push unless the person asks |
| Does it have other files or scripts? | No | No | No |
| Does it fit our rules? | **No.** It needs `pytest-cov`, which we don't have. And its goal is 100%, not finding failures | **No.** With us, a person decides each commit | Yes, with a condition |
| Decision | Rejected | Rejected | **Accepted** |

## The condition

`git-commit` has `allowed-tools: shell(git:*)`. An editor that uses that field can run **any** `git` command without asking, also `git push`. The text of the skill says that it won't, but a text isn't a lock. We add this rule to `AGENTS.md`: no commit and no push if the person hasn't asked for it in that chat.

## Installation

```bash
npx skills@1.13.1 add github/awesome-copilot --skill git-commit --agent github-copilot cursor
```

It creates `.agents/skills/git-commit/` and `skills-lock.json`, which says where it comes from and which commit was installed. Both go in the repository.

To update it, first `npx skills check`, then read what has changed, and then decide. An update is new code from another person.
