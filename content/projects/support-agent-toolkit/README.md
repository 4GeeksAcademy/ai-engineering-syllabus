# Your Team's Agent Toolkit

<!-- hide -->

By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

[![build by developers](https://img.shields.io/badge/build_by-Developers-blue)](https://4geeks.com)
[![4Geeks Academy](https://img.shields.io/twitter/follow/4geeksacademy?style=social&logo=x)](https://x.com/4geeksacademy)

_Estas instrucciones están [disponibles en español](./README.es.md)._

**Before you start**: 📗 [Read the instructions](https://4geeks.com/lesson/how-to-start-a-project) on how to start a coding project.

> We need you! These exercises are built and maintained collaboratively by people like you. If you find a bug 🐞 or a typo, please contribute and/or report it.

<!-- endhide -->

---

## 🎯 Your challenge

> 📌 This project continues **From Business Request to Tested Feature**. You'll work in the same repository, in a new branch.

Last week you explained the same thing to the agent four times: which three commands it has to run before it finishes. You also explained how to write a spec, twice, and the second one was worse because you were in a hurry.

And this morning, Raquel brought a ticket that was urgent, and the program had put it in LOW. It should go into the golden set, so it doesn't happen again. Who remembers how to do it, without copying the phone number of the customer?

What you explain twice should be in the repository. In this project you'll prepare a small **toolkit**, so any person of the team, with their own editor, gets the same way of working:

| Tool | Where it comes from | Who begins it |
| ---- | ------------------- | ------------- |
| `/check` | You write it | Always a person, with its name |
| A public skill | Another person wrote it. **You review it before you install it** | The agent, when it fits |
| `write-spec` | You write it, from the spec that you already have | The agent, when it fits |
| `add-golden-case` | You write it | The agent, when it fits |

### What your team will see

Raquel's ticket arrives, and the agent already knows how it's done. It also knows what it **can't** decide:

```text
You:    This ticket was urgent, and the program put it in LOW. I don't want it to happen again.
        "Hello! Lovely shop, everything arrived really fast :) ..."

Agent:  I'm going to use add-golden-case. I have taken out the name and the phone number.
        I need a person to tell me:
        1. The right category: DELIVERY, RETURN, BILLING, TECHNICAL or COMPLAINT
        2. The right priority: LOW, MEDIUM or HIGH
        3. Who decided it, and when
        I can't choose them: that would be measuring the model with its own opinion.
```

It's an example: your agent will use other words.

---

## 🌱 How to Start the Project

1. Open **your** copy of the Support Ticket Triage repository, on your computer or in Codespaces. If you didn't finish the previous project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of [its solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-replies/.learn/solution), which has all the ones of before. Its `README.md` says which libraries you need.

2. Update `main` and create the branch for this project:

   ```bash
   git switch main
   git pull
   git switch -c feature/agent-toolkit
   ```

3. Check that you start from something that works:

   ```bash
   uv run pytest
   uv run ruff check
   uv run pyright
   ```

   Each command ends with a line like these. If you wrote your own tests, your number can be different from 42, but none can fail:

   ```text
   42 passed, 1 deselected
   All checks passed!
   0 errors, 0 warnings, 0 informations
   ```

4. Check that you have Node.js, because the program that installs public skills needs it:

   ```bash
   node --version
   ```

   You'll see a version number, such as `v24.1.0`.

   If the command isn't found in Codespaces, run `nvm install --lts` and open a new terminal. On your computer, install it from [nodejs.org](https://nodejs.org).

5. Check that `.env` has the fake key. You'll only need the real one in stage 4.

The agent spends the monthly budget of your key: start a new chat in each stage. The project needs **22 calls** in stage 4, and 10 very short chats in stage 5. You can see the available models in your 4Geeks profile, in **Resources → LLM API Keys → View details**.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `.agents/skills/<name>/SKILL.md` | One folder for each skill. Copilot in VS Code and Cursor (now called Grok Build) read them here |
| `docs/toolkit/public-skill.md` | What you read before you installed something from another person |
| `docs/drafts-export/spec.md` | The first spec that your skill writes |
| `data/golden_cases.md` | Where each new case comes from, and who decided its answer |
| `docs/toolkit/activation.md` | When the skills activate, and when they don't |

You'll use the same checklist in all the skills: **one goal, declared inputs, structured output, acceptance criteria, and what to do when something goes wrong**.

### Stage 1: The command `/check`

- [ ] Create `.agents/skills/check/SKILL.md`. The last line of its header is what turns it into a command: the agent can't begin it alone

  ```text
  ---
  name: check
  description: ...
  disable-model-invocation: true
  ---
  ```

- [ ] Write its steps: run ruff, pyright and pytest, **all three even if one fails**, and answer with a short table. It doesn't fix anything
- [ ] In a new chat, write `/check`. Then open another one and ask `Is the project healthy?`: it shouldn't activate
- [ ] Break something on purpose, such as an `import` that isn't used, and run `/check` again. When you finish, leave it as it was
- [ ] Commit: `chore: add the check command`

**Expected output:** the table tells the truth in both cases, and the agent hasn't corrected your mistake.

> Note: Doesn't `/check` appear? The `name` has to be the same as the folder. If everything is right, open a new chat or restart the editor.

### Stage 2: A skill from another person

A skill is text, but your agent will obey it with your permissions: your files, your terminal and your Internet connection. Review it like the code of a stranger.

- [ ] Choose something that your repository needs, and look for it. For example: commits, documentation or tests

  In Git Bash, macOS, Linux or Codespaces:

  ```bash
  npx skills@1.13.1 find commit
  ```

  In PowerShell:

  ```powershell
  npx.cmd skills@1.13.1 find commit
  ```

  You'll see a list of skills. Each one has its owner, its name, its number of installations and a link. If it asks `Ok to proceed?` before that, write `y`.

- [ ] Open **2 or 3 candidates** on GitHub and read each `SKILL.md` complete, with its scripts if it has them. Don't install anything yet
- [ ] In `docs/toolkit/public-skill.md`, answer for each one:

  1. What does it do, in one sentence?
  2. Which commands does it run, and which files does it change?
  3. Does it use the Internet, or ask for a key?
  4. Does it need something that you don't have?
  5. Does it contradict your `AGENTS.md`?
  6. Do you accept it? Why, and with which condition?

- [ ] Install only the one that you accept. Change the owner, the repository and the name:

  In Git Bash, macOS, Linux or Codespaces:

  ```bash
  npx skills@1.13.1 add <owner>/<repository> --skill <name> --agent github-copilot cursor
  ```

  In PowerShell:

  ```powershell
  npx.cmd skills@1.13.1 add <owner>/<repository> --skill <name> --agent github-copilot cursor
  ```

- [ ] Read with `git diff` or `git status` what it has created: the folder of the skill, and `skills-lock.json`, which says where it comes from
- [ ] Use it once for a real task
- [ ] Commit: `chore: install a reviewed public skill`

**Expected output:** at least one candidate rejected, with a reason that comes from its text.

This is an example of a rejection, and it's a real skill with thousands of installations:

> **`pytest-coverage`**, from `github/awesome-copilot`. It runs `pytest --cov` and adds tests until every line is covered. **Rejected:** it needs `pytest-cov`, which we don't have, and its goal is a number. A test can run a line without checking anything, and we want tests that find mistakes.

> Note: The number of installations says that it's popular, not that it's good for you. And `npx skills` sends anonymous usage data. If you don't want that, write `DISABLE_TELEMETRY=1` before the command. In PowerShell, run `$env:DISABLE_TELEMETRY=1` first.

### Stage 3: `write-spec`

- [ ] Look at how you wrote `docs/reply-drafts/spec.md`: what did you need to know, what did you ask and in which order did you work? That's your skill
- [ ] Write `.agents/skills/write-spec/SKILL.md` with the five points of the checklist. It has to **stop after its questions** and wait for the answers. It uses your spec as the format
- [ ] In a new chat, copy [message 1 of Raquel](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-agent-toolkit/raquel-messages.md) and ask for its spec. Don't say the name of the skill
- [ ] When it has asked its questions, and not before, read [part 1 of her answers](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-agent-toolkit/raquel-answers.md) and answer it
- [ ] Check `docs/drafts-export/spec.md` with the acceptance criteria of your own skill. If something is wrong, correct **the skill**, delete the file and repeat
- [ ] Make two commits: `feat: add the write-spec skill` and `docs: add the spec of the drafts export`

**Expected output:** a spec that you would have signed, with all its requirements pending. Nothing is built in this project.

> Note: Raquel wants an order of the rows that isn't the one of R7. Did your skill see it?

### Stage 4: `add-golden-case`

- [ ] Write `.agents/skills/add-golden-case/SKILL.md`. It has to meet these four conditions:
  - The case comes from a **real failure**: somebody can say what the program answered
  - It takes out the personal data, and it doesn't change anything else
  - It **asks a person** for the right category and the right priority. It doesn't propose them
  - It saves the case in `data/golden_set.json`, and where it comes from in `data/golden_cases.md`
- [ ] Commit: `feat: add the add-golden-case skill`
- [ ] Your test asks for exactly 10 cases. Change it **yourself**: the first ten have to be still there, without repeated cases, and with at least 4 normal, 3 edge and 3 tricky ones. Commit: `test: let the golden set grow`
- [ ] In a new chat, copy message 2 of Raquel. When the skill asks, read part 2 of her answers
- [ ] Read the change with `git diff`. Are the ten cases of before the same? Is there any name or phone number?
- [ ] Commit: `test: add a golden case from a real failure`

The scores of `evals/` were made with 10 cases. If you evaluate only one version with 11, `compare.py` doesn't notice, and it can say this:

```text
| Priority | 9/10 | 11/10 |
```

- [ ] Write your real key in `.env`, evaluate **both** versions again with `uv run evaluate.py triage_v1` and `uv run evaluate.py triage_v2`, and put the fake one back
- [ ] Add the new comparison to `evals/REPORT.md`, and say if it changes your decision
- [ ] Commit: `docs: evaluate both prompts with the new case`

**Expected output:** a new case that anybody can trust, because it says who decided its answer.

> Note: Does your version of the prompt get the new case right? Perfect: now you'll know if a future change breaks it.

### Stage 5: Do they activate when they should?

A good skill that doesn't activate is a file that nobody reads. And if it activates when it shouldn't, it's worse.

- [ ] For each one of your two skills, write **5 requests**: 3 that must activate it and 2 that mustn't. Use the words of Raquel or of a classmate, without the name of the skill. The 2 have to be **similar** requests: "what time is it?" doesn't prove anything
- [ ] Send each one in a new chat, and add at the end: `Don't change any file yet. First tell me what you're going to do.`
- [ ] Look in the chat if it opened the `SKILL.md`. Don't ask the agent: it can say that it used it without opening it
- [ ] In `docs/toolkit/activation.md`, write what you expected and what happened
- [ ] If one fails, change its **description**, repeat that request and write what you changed. The steps don't matter here: the agent hasn't read them yet
- [ ] Update `memory-bank/status.md` and `memory-bank/plan.md`
- [ ] Commit: `docs: add the activation test`

**Expected output:** a table of 10 requests with what happened in each one.

### Check your work

- [ ] `/check` says that everything is right, and `uv run pytest` passes without the Internet
- [ ] Each skill has the five points of the checklist
- [ ] `git diff main -- tests/acceptance` doesn't show anything
- [ ] There isn't any name, phone number or key in the files that you have added

⚠️ **IMPORTANT:** The agent can propose and write. You decide, read each change, check it and answer for it.

> Note: In class you will probably finish `/check` and begin the review of the public skills.

---

## ✅ What We Will Evaluate

- [ ] `/check` runs the three commands, informs without fixing, and only a person can begin it
- [ ] `public-skill.md` answers the six questions for at least 2 candidates, rejects at least one, and the reasons come from their text
- [ ] The installed skill is in the repository with `skills-lock.json`
- [ ] `write-spec` and `add-golden-case` have one goal, declared inputs, structured output, acceptance criteria and what to do when something goes wrong
- [ ] `write-spec` asks before it writes, and `drafts-export/spec.md` has Raquel's answers
- [ ] The new case comes from the real failure, doesn't have personal data, and `golden_cases.md` says who decided its answer
- [ ] The test of the golden set still protects the first ten cases, and both versions of the prompt were evaluated with 11
- [ ] `activation.md` has 3 requests that must activate each skill and 2 that mustn't, with the real result

> Note: You won't be evaluated on activating all of them at the first try. A failure with its correction is worth more than ten "yes".

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `feature/agent-toolkit` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The public skill that you rejected, and the sentence of its text that made you decide
   - The result of `/check`
   - A request that didn't do what you expected, and what you changed
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too. Check also that `.env` isn't in the list of files.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge the Pull Request into `main`. Your next project begins there.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
