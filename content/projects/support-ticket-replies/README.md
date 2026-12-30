# From Business Request to Tested Feature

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

> 📌 This project continues **Agent-Ready Ticket Triage**. You'll work in the same repository, in a new branch.

This message from Raquel arrived this morning:

> "The triage works very well. Now what takes our time is **writing the answers**. We receive about 60 tickets a day, and each one takes us around 5 minutes.
>
> Could the program write them? In the customer's language, if it can. Somebody from my team will read it before we send it, or at least the difficult ones. It has to be fast and sound like us, not like a robot.
>
> Oh, and it can't promise things. Last month somebody promised a refund that we couldn't give, and it was a disaster. If checking that is complicated, leave it for next week, but don't forget it!
>
> Can I see something on Friday?"

You could copy the message to the agent, and in ten minutes you would have a program. It would also have answers that nobody gave: what is "fast"? Which tickets are the difficult ones? What if the ticket doesn't have the order number?

In this project, **the agent writes the code, and you write what "it's done" means** before it begins.

### What Raquel will see

```text
$ uv run replies.py
=== Reply drafts. Nothing has been sent ===
Prompt: reply_v1 | Model: your-model

KLV-B01 | HIGH | draft in English
  We're sorry. You received the order of another person, and we understand that you need your glasses.

  We're going to look for your order today. Please send us your order number and a photo of the label.

  The Kelvia support team
  Missing: Order number, Photo of the label
...
KLV-B07 | LOW | needs a person: The answer of the model wasn't valid
...
Drafts to review: 7 of 8
Total cost: $0.002086

Saved in output/drafts.json
```

And what another developer will see in your history, from the bottom to the top:

```text
docs: add the review of the first drafts
feat: write a reply draft for each ticket
test: add the acceptance tests of the reply drafts
docs: add the spec of the reply drafts
docs: add the note about the reply drafts
```

---

## 🌱 How to Start the Project

1. Open **your** copy of the Support Ticket Triage repository, on your computer or in Codespaces. If you didn't finish the previous project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of the solution of the [measured version](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-evals/.learn/solution), and then the ones of the [agent-ready version](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/agent-ready-triage/.learn/solution).

2. Update `main` and create the branch for this project:

   ```bash
   git switch main
   git pull
   git switch -c feature/reply-drafts
   ```

3. Check that you start from something that works:

   ```bash
   uv run pytest
   uv run ruff check
   uv run pyright
   ```

   Each command ends with a line like these. If you wrote your own tests, your number can be different from 29, but none can fail:

   ```text
   29 passed, 1 deselected
   All checks passed!
   0 errors, 0 warnings, 0 informations
   ```

4. Create the folder for your documents, `docs/reply-drafts/`, and the one for your tests, `tests/acceptance/`.

The tests don't call the model. `uv run replies.py` makes one call for each ticket, 8 in total, and you'll need it once or twice. The agent spends the same monthly budget: start a new chat in each stage. You can see the available models in your 4Geeks profile, in **Resources → LLM API Keys → View details**.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | What it answers |
| ---- | --------------- |
| `docs/reply-drafts/note.md` | Is it worth it? |
| `docs/reply-drafts/spec.md` | What does it have to do, and how will we check it? |
| `docs/reply-drafts/plan.md` | How will we build it? |
| `docs/reply-drafts/tasks.md` | In which order, and what is left? |
| `tests/acceptance/` | Is it done? |
| `replies.py` and `prompts/reply_v1.md` | The code, which the agent writes |
| `docs/reply-drafts/review.md` | Are the drafts useful? |

### Stage 1: Is it worth it?

- [ ] Read the message again, and write the questions that you would ask Raquel. Look for at least 5 things that two people could understand in a different way
- [ ] When you have your list, and not before, read [Raquel's answers](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/support-ticket-replies/raquel-answers.md)
- [ ] Write `note.md`, one page at most, with:
  - The **user** and what they do **today**, with its time
  - The **metric** that will say if it works
  - The **saving** that you estimate, minus what the model costs. Use the cost of a call of your log, `logs/triage.jsonl`, for now
  - What **stays out**
  - The **main risk**
- [ ] Commit: `docs: add the note about the reply drafts`

**Expected output:** a note that Raquel can read in two minutes and answer "yes" or "no".

> Note: Careful with the saving. If a person still reads each draft, you don't save the 5 minutes. And what happens with the drafts that don't help?

### Stage 2: What does it have to do?

- [ ] In `spec.md`, write between 8 and 12 requirements in EARS, each one with its ID and **how it's checked**: a test, or a person
- [ ] Include what can go wrong: the ticket has no valid triage, the answer isn't valid, the model doesn't answer
- [ ] Write the decisions that weren't in the message, and what stays out
- [ ] Include the requirement of the refunds: if a draft promises one, a person has to look at it. **Mark it as pending**, with the word `pending`
- [ ] In `plan.md`, write which files you'll create, which ones don't change, and the signatures of the functions
- [ ] In `tasks.md`, write small tasks. Each one cites its requirements and says how to check it. The one of the refunds is there, without doing it
- [ ] Ask the agent in a new chat: `Read docs/reply-drafts/. You're going to build it. What would you have to ask me? Don't write any code.` Improve the spec with its questions
- [ ] Commit: `docs: add the spec of the reply drafts`

**Expected output:** the agent doesn't have any important question left.

⚠️ **IMPORTANT:** Two decisions are fixed. There is **one single call** to the model for each ticket, validated with Pydantic. And the program **can't send anything**: it only saves `output/drafts.json`.

### Stage 3: The tests, in red

- [ ] Create `replies.py` only with the signatures of your plan. Each function has one line: `raise NotImplementedError`. Add to `models.py` the models that you need
- [ ] Ask the agent for a test for each requirement that is checked with a test. The name says which one, such as `test_r4_...`. They don't call the model: replace `ask` with a prepared answer, as you did in other tests
- [ ] Read each test and answer: **if the program did it wrong, would this test find it?** If it wouldn't, change it
- [ ] Run `uv run pytest`. The new ones fail with `NotImplementedError`, and the 29 of before pass
- [ ] Add a rule to `AGENTS.md`: the agent doesn't change `tests/acceptance/`. If a test seems wrong, it stops and explains why
- [ ] Commit: `test: add the acceptance tests of the reply drafts`

**Expected output:** tests in red for the right reason. If they fail with `ImportError`, they still don't say anything about your program.

### Stage 4: The agent writes

- [ ] In a new chat, ask it to do your tasks **one by one**, and to stop after each one
- [ ] After each task, read the change with `git diff` and run its tests. Compare it with the spec, not with what you imagined
- [ ] If something isn't right, first ask yourself if the spec said it. If it didn't, change the spec before the code
- [ ] When you finish, `uv run pytest`, `uv run ruff check` and `uv run pyright` pass
- [ ] Commit: `feat: write a reply draft for each ticket`. If you prefer, make one commit for each task

**Expected output:** all the tests are green, and this command, with the ID of your commit of stage 3, doesn't show anything:

```bash
git diff <commit-of-the-tests> -- tests/acceptance
```

> Note: Is a test really wrong? Change it **yourself**, in a separate commit that explains why. It's normal, and it's very different from the agent doing it in silence.

### Stage 5: Are the drafts useful?

Green tests say that the program does what you wrote. They don't say if the texts are good.

- [ ] Write your real key in `.env`, and run `uv run main.py` and `uv run replies.py`. The first one shows the triage of the 8 tickets, and the second one, how many drafts there are to review and the cost. When you finish, put the fake one back
- [ ] In `review.md`, write for each one of the 8 tickets if you would send the draft **as it is**, **with changes** or **not**, and why. Check also the language
- [ ] Compare the result with the metric of your note, and update the cost with the real one
- [ ] Write one thing that the review found and that no test could find
- [ ] Update `memory-bank/status.md` and `memory-bank/plan.md`. The check of the refunds is the next task
- [ ] Commit: `docs: add the review of the first drafts`

**Expected output:** you can tell Raquel, with a number, if the drafts are ready to be used by her team.

### Check your work

- [ ] Each requirement of `spec.md` has a test, a person who checks it, or the word `pending`
- [ ] In `git log --oneline`, the spec comes before the tests, and the tests before the code
- [ ] Turn off the Internet: `uv run pytest` still passes
- [ ] In `logs/triage.jsonl` there isn't any text of a ticket or of a draft

⚠️ **IMPORTANT:** The agent can propose and write. You decide, read each change, check it and answer for it.

> Note: In class you will probably finish your list of questions and begin the note.
>
> Note: Does a draft promise a refund? Don't fix it now. Write it in your review: it's the best reason to do the next task.

---

## ✅ What We Will Evaluate

- [ ] `note.md` has the user, the metric, the situation today, the saving minus the cost, what stays out and the main risk
- [ ] `spec.md` solves the ambiguities of the message, and each requirement says how it's checked
- [ ] `tasks.md` cites the requirements, and the task of the refunds is pending
- [ ] The history shows the spec, the tests in red and the code, in that order
- [ ] `uv run pytest` passes without calling the model, with the 29 tests of before, and the agent hasn't changed the acceptance tests
- [ ] There is one call for each ticket, validated with Pydantic, and a failure in one doesn't stop the others
- [ ] `review.md` has a decision for each draft, and compares the result with the metric
- [ ] The key and `.env` aren't in the repository

> Note: You won't be evaluated on how good the drafts are, but on knowing how good they are.

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `feature/reply-drafts` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The ambiguity of the message that would have caused the biggest problem, and how you solved it
   - The result of `uv run pytest`, `uv run ruff check` and `uv run pyright`
   - How many of the 8 drafts you would send, and what no test found
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too. Check also that `.env` isn't in the list of files.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge the Pull Request into `main`. You'll do the pending task in another project, and it starts there.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
