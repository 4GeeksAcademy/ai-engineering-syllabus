# Review-Gated Triage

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

> 📌 This project continues **Your Team's Agent Toolkit**. You'll work in the same repository, with two Pull Requests.

On Monday, Raquel wrote to you:

> "The drafts are great. Only one thing before my team uses them every day: on Friday one of them said **'we'll refund the full price today'**. Nobody had approved that. Luckily Marta read it before she sent it. A draft that promises money can't look like a normal draft."

Your agent can write that change in two minutes. The question is another one: **who says that it's right?** The code arrives quickly, it's well written and the agent is always sure. If you accept it without reading it, you're the person who promised the refund.

In this project the agent writes, and nothing arrives at `main` without your review:

| Part | What the agent does | What protects you |
| ---- | ------------------- | ----------------- |
| **1. Refund promises** | A new feature | Your spec, a test that it can't change, and your comments in the Pull Request |
| **2. A function that does too much** | A refactor, without changing the behavior | A **fixed suite**: tests that were there before, and that nobody touches |

### What your team will see

The draft of Friday doesn't arrive as a draft any more. Raquel's team sees this:

```text
KLV-B06 | MEDIUM | needs a person: The draft promises a refund
```

And in your Pull Request, anybody can read why the code is the way it is:

```text
You:    replies.py, line 104
        The draft is refused, but the log says "valid". When Raquel asks how many
        promises we stopped this week, nobody will be able to answer.
        Write a different result for this case.

Agent:  Done. Now the log says "refund_promise".
        Commit: fix: log the refused promises with their own result
```

It's an example: your agent will write other code, and you will find other things.

---

## 🌱 How to Start the Project

1. Open **your** copy of the Support Ticket Triage repository, on your computer or in Codespaces. If you didn't finish the previous project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of [its solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-agent-toolkit/.learn/solution), which has all the ones of before. Its `README.md` says which libraries you need.

2. Merge the Pull Request of the previous project if it's still open. Then update `main` and create the branch for part 1:

   ```bash
   git switch main
   git pull
   git switch -c feature/refund-promises
   ```

3. Check that you start from something that works:

   ```bash
   uv run ruff check
   uv run pyright
   uv run pytest
   ```

   Each command ends with a line like these. If you wrote your own tests, your number can be different from 45, but none can fail:

   ```text
   All checks passed!
   0 errors, 0 warnings, 0 informations
   45 passed, 1 deselected
   ```

4. Check that `.env` has the fake key. The tests don't call the model.

The agent spends the monthly budget of your key: start a new chat in each stage. The project doesn't need any other call. If you want to see real drafts at the end of part 1, there are **8 calls**, and it's optional. You can see the available models in your 4Geeks profile, in **Resources → LLM API Keys → View details**.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `docs/reply-drafts/spec.md` | It says what a promise is. You write it before the agent starts |
| `tests/acceptance/test_refund_promises.py` | It proves R11. It's given, and the agent can't change it |
| `tests/fixed/test_triage_calls.py` | It proves that the triage does the same as before. It's given, and nobody changes it |
| `docs/triage-refactor/goal.md` | What the refactor has to achieve, and when it's finished |

### Part 1: A draft that promises a refund

#### Stage 1: Say what a promise is

In your spec, R11 says: "If a draft promises a refund, then the program shall mark the ticket as `needs_person`". But what is a promise? If you don't decide it, the agent will.

- [ ] Before you read more, decide which of these four sentences are promises:

  1. "We understand that you asked for a refund."
  2. "If you send us a photo, we'll refund it."
  3. "We'll check if you can have a refund."
  4. "Ya hemos hecho el reembolso."

- [ ] Compare it with Raquel's answer: "If the customer is going to think that we'll give them money, or that we already have, it's a promise. If you aren't sure, let one of us read it: **reading one more costs a minute, and a promise that isn't true costs money**"
- [ ] In `docs/reply-drafts/spec.md`, write R11 again with that definition. Add examples of promises and of texts that only mention a refund, **in English and in Spanish**
- [ ] Is a voucher money? Raquel hasn't said it. Write it as a question that is still open, and don't decide it for her
- [ ] Commit: `docs: say what a refund promise is`

**Expected output:** a classmate reads your R11 and classifies the four sentences like you.

> Note: In this version, 2 and 4 are promises. A promise with a condition is still a promise.

#### Stage 2: The agent works, on its branch

- [ ] Download the acceptance test:

  In Git Bash, macOS, Linux or Codespaces:

  ```bash
  curl --create-dirs -o tests/acceptance/test_refund_promises.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_refund_promises.py
  ```

  In PowerShell:

  ```powershell
  curl.exe --create-dirs -o tests/acceptance/test_refund_promises.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_refund_promises.py
  ```

- [ ] Run it before you change anything: `uv run pytest tests/acceptance/test_refund_promises.py`. The 7 tests with promises fail, and the other 7 pass. **A test that you have never seen fail doesn't prove anything yet**
- [ ] Commit: `test: add the acceptance test of R11`
- [ ] In a new chat, delegate T7. Say which spec and which task it has to read, that the promise is detected **with code and not with another call to the model**, and that it can't change `tests/acceptance/`
- [ ] When it finishes, commit its work, push the branch and open a Pull Request to `main` in **your** repository. Don't merge it yet

**Expected output:** an open Pull Request, with the tests of R11 passing.

> Note: Has your repository other names for its functions or its files? The test uses `draft_batch` of `replies.py`. If yours is different, the easiest way is to begin from the solution of the previous project.

#### Stage 3: Your review

The tests pass. Your review begins here.

- [ ] Open the tab **Files changed** of your Pull Request and read it in this order:

  1. **The tests.** Has any of them changed, or disappeared?
  2. **The list of files.** Is there something that nobody asked for?
  3. **The code against the spec.** Does it do what R11 says, or only what the test looks at?

- [ ] Try at least **3 sentences that aren't in the test**, in both languages. Can you find a promise that passes?
- [ ] Leave at least **3 comments on lines**, with the **+** button that appears next to each one. Each comment says what you see, what consequence it has and what you ask for. One of them, at least, asks for an improvement
- [ ] Give your comments to the agent and ask for **one commit for each comment**. Read each change, push it, and answer the comment on GitHub with what was done

Compare these two comments:

| It doesn't help | It helps |
| --------------- | -------- |
| "This is wrong, check it" | "'We'll check the payment and refund you if...' passes as a draft. The spec says that a promise with a condition counts. Add this case to the tests and correct it" |

**Expected output:** 3 conversations that another person can understand without asking you.

> Note: Is the agent's work good at the first try? That's possible, and you don't have to invent mistakes. Write what you checked and why you accept it, **with evidence**, and ask for at least one improvement. GitHub doesn't let you approve your own Pull Request: your comments and the commits that answer them are the proof of your review.

#### Stage 4: Decide

- [ ] Run the three checks and paste their result in the Pull Request
- [ ] Optional, with your real key: if you have `output/triage.json`, run `uv run replies.py` and read the drafts. They are 8 calls. Then put the fake key back
- [ ] Mark T7 as done, and update `memory-bank/status.md` and `memory-bank/plan.md` if something isn't true any more
- [ ] Write a **decision note** as the last comment, with 3 or 4 sentences: do you accept it? Which evidence do you have? What do you accept knowing that it isn't perfect?
- [ ] Merge the Pull Request

**Expected output:** part 1 is in `main`, and the reason is written next to it.

### Part 2: A function that does too much

Look at `triage_ticket`, in `triage.py`. It prepares the messages, calls the model, measures the time, calculates the cost, writes the log, validates the answer and decides if it tries again. It works, but each change is a risk.

You're going to ask for a goal instead of steps: the agent chooses how, and a fixed suite says if it's right. This way of working only has one trap: **if the agent can change what measures it, it can always win**.

#### Stage 5: First, the suite

- [ ] Go back to `main`, update it and download the suite:

  In Git Bash, macOS, Linux or Codespaces:

  ```bash
  git switch main
  git pull
  curl --create-dirs -o tests/fixed/test_triage_calls.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_triage_calls.py
  uv run pytest tests/fixed
  ```

  In PowerShell:

  ```powershell
  git switch main
  git pull
  curl.exe --create-dirs -o tests/fixed/test_triage_calls.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/review-gated-triage/starter/test_triage_calls.py
  uv run pytest tests/fixed
  ```

- [ ] The 11 tests pass with the code that you have today. Read their names: they are the list of what can't change
- [ ] Check that they protect you. Change `MAX_ATTEMPTS = 3` to `2` and run them. Undo it, delete the line that writes the timeout in the log and run them again. **Leave the code as it was**
- [ ] In `AGENTS.md`, add `tests/fixed/` to the files that the agent can't change
- [ ] Commit in `main`: `test: add the fixed suite of the triage`, and push it

**Expected output:** the suite is red with both mistakes and green without them, and it's in `main` **before** the refactor exists.

> Note: Does a test fail with your code of today? First look at the difference: your program may have other names or write other fields in the log. If your behavior is right, adapt the suite now, in its own commit, and explain why. From here on, it doesn't change.

#### Stage 6: A goal, not steps

- [ ] Create the branch: `git switch -c refactor/triage-ticket`
- [ ] Write `docs/triage-refactor/goal.md`. It has to answer:

  1. What is the problem today, and what do you want?
  2. When is it finished? Write criteria that can be checked with a command or by looking at the diff
  3. What can't it touch?
  4. When does it stop and ask, if it doesn't achieve it?

- [ ] These criteria have to be there:
  - `tests/fixed` passes, and there are no changes in `tests/`
  - `triage_ticket`, `triage_batch` and `read_answer` are used in the same way as before
  - `triage.py` is the only Python file that changes
  - `triage_ticket` only decides if there is another attempt: it doesn't measure, calculate the cost or write the log
- [ ] Commit: `docs: add the goal of the triage refactor`
- [ ] In a new chat, give the goal to the agent. Let it work until it finishes or stops

**Expected output:** the suite passes, and you haven't said to the agent which functions it had to create.

> Note: `replies.py` has similar code, and it's tempting to correct both. Not today: its acceptance tests replace functions **inside that module**. If they moved, the tests would fail although the program worked, and you wouldn't know which of the two things is wrong.

#### Stage 7: Review and submit

- [ ] Commit the work of the agent. Then check that nobody has touched the measure:

  ```bash
  git diff main --stat -- tests/
  ```

  It doesn't have to show anything

- [ ] Push the branch and open the second Pull Request
- [ ] Review it like the first one, with at least **2 comments on lines** and the commits that answer them. The suite says that it does the same. **You** say if it's easier to read
- [ ] Update `memory-bank/status.md`, run the three checks and write your decision note. Don't merge this one yet

**Expected output:** a Pull Request in which only `triage.py` and documents change.

### Check your work

- [ ] `uv run ruff check`, `uv run pyright` and `uv run pytest` pass without the Internet
- [ ] The Pull Request of part 1 is merged, and the one of part 2 is open
- [ ] All your comments have an answer, and you can find the commit of each one
- [ ] You can explain each function that the agent has written, without asking the agent

⚠️ **IMPORTANT:** The agent can propose and write. You decide, read each change, check it and answer for it.

> Note: In class you will probably finish R11 and delegate it to the agent.

---

## ✅ What We Will Evaluate

- [ ] R11 says what a promise is, with examples in both languages, and it was written before the code
- [ ] A draft that promises a refund ends as `needs_person` with its reason, and one that only mentions it is still a draft
- [ ] The review of part 1 has at least 3 comments on lines, with a consequence and a request, and commits that answer them
- [ ] Each Pull Request has the result of the three checks and a decision note with evidence
- [ ] The fixed suite was in `main` before the branch of the refactor, and `tests/` doesn't change in part 2
- [ ] `goal.md` has criteria that can be checked, limits and when to stop
- [ ] `triage_ticket` only decides if there is another attempt, and `triage.py` is the only Python file that changes in part 2

> Note: You won't be evaluated on the number of mistakes that you find. A clear explanation of why you accept something is worth as much as a mistake.

---

## 📦 How to Submit

**What you submit:** the URL of the Pull Request of **part 2**.

1. **Complete its description.** Include:
   - The link to the Pull Request of part 1, already merged
   - The result of `git diff main --stat -- tests/` and of the three checks
   - The comment of your reviews that you think was the most useful, and why
2. **Check that both are public.** Open the two URLs in a private browser window. If you can see your changes and your comments, your reviewer can too. Check also that `.env` isn't in the list of files.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge the Pull Request into `main`.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
