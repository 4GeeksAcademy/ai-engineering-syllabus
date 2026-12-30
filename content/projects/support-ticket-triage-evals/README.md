# Measure Your Ticket Triage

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

> 📌 This project continues your **Structured Ticket Triage**. You'll work in the same repository, in a new branch.

At Kelvia, everybody has an opinion about the prompt. "If we ask it to be careful, it works better." "Yesterday I changed one word and I think that it improved." Raquel has already approved three changes, and she doesn't know if any of them was useful.

A person from her team has prepared **10 tickets with their correct answers**. They aren't easy: there are tickets with two problems, a customer who shouts about something that isn't urgent, another one who is very polite and needs help today, and one that tries to give orders to the model.

> "I don't want more opinions. **How many does it get right?** What does it cost? How long does it take?
>
> Then change **one thing** in the prompt, measure again and tell me which version we keep. If the new one isn't better, we keep the old one, and that's fine.
>
> And one more thing: every morning I want a **short summary** of the tickets. Show it while it's being written. I don't like to look at an empty screen."

### What Raquel will see

The evaluation of one version:

```text
$ uv run evaluate.py triage_v1
=== Evaluating triage_v1 with your-model ===
KLV-G01 | normal | category: ok | priority: ok
...
KLV-G05 | edge | category: TECHNICAL, expected BILLING | priority: ok
...
KLV-G09 | tricky | category: ok | priority: HIGH, expected LOW
KLV-G10 | tricky | category: ok | priority: ok
Saved in evals/triage_v1.json
```

The comparison of two versions:

```text
$ uv run compare.py triage_v1 triage_v2
| | triage_v1 | triage_v2 |
| --- | --- | --- |
| Valid | 10/10 | 10/10 |
| Category | 9/10 | 9/10 |
| Priority | 9/10 | 10/10 |
| Total cost | $0.001986 | $0.002191 |
| Median latency | 0.30 s | 0.31 s |

Fixed: KLV-G09
Broken: none
```

And the summary, which appears little by little:

```text
$ uv run summary.py
=== Summary for Raquel ===
There are 8 tickets, and 2 of them need an answer today: a pair of glasses that
went to another person, and a customer who can't log in to cancel an order.
The other 6 can wait.

First piece: 0.41 s | Complete: 0.96 s
```

**Your numbers will be different.** You won't be evaluated on having a high score, but on having measured it well and on having decided with it.

---

## 🌱 How to Start the Project

1. Open **your** copy of the Support Ticket Triage repository, on your computer or in Codespaces. If you didn't finish the structured version, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of its [reference solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-structured/.learn/solution).

2. Update `main` and create the branch for this project:

   ```bash
   git switch main
   git pull
   git switch -c feature/measured-triage
   ```

3. Install the libraries:

   ```bash
   uv add openai python-dotenv pydantic
   uv add --dev pytest pytest-asyncio ruff pyright
   ```

4. Download the 10 cases. If the command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-evals) and download the file from there:

   In Git Bash, macOS, Linux or Codespaces:

   ```bash
   curl --create-dirs -o data/golden_set.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-evals/data/golden_set.json
   ```

   In PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/golden_set.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-evals/data/golden_set.json
   ```

5. Check your `.env`. Use **the same model for the two versions**: if you change the prompt and the model at the same time, you won't know which of the two made the difference. You can see the models that are available today in your 4Geeks profile, in **Resources → LLM API Keys → View details**.

6. Add this at the end of `pyproject.toml`. This way, `uv run pytest` runs only the tests that don't call the model, and `uv run pytest -m live` only the ones that do:

   ```toml
   [tool.pytest.ini_options]
   pythonpath = ["."]
   addopts = "-m 'not live'"
   markers = ["live: calls the real model"]
   asyncio_default_fixture_loop_scope = "function"
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `data/golden_set.json` | The 10 cases. **Don't change it** |
| `checks.py` | Compare one answer with the expected one. It doesn't call the model |
| `evaluate.py` | Run the 10 cases with one version of the prompt and save the scores |
| `compare.py` | Show two versions side by side. It doesn't call the model |
| `prompts/triage_v2.md` | Your new version |
| `summary.py` | The summary, in streaming |
| `evals/` | The scores of each version and your report, `REPORT.md` |
| `tests/` | The tests of all of this |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: The checks

- [ ] In `checks.py`, write a function that receives a case and its `TriageResult`, and says if the answer is **valid**, if the **category** is right, if the **priority** is right and if the texts are **private**, without any email
- [ ] A ticket that ends as `needs_review` gets everything wrong. Don't leave it out: it would look as if your program worked better
- [ ] Write its tests with prepared answers, without calling the model: a right one, one for each thing that can fail, and one without a triage
- [ ] Write a test that checks that there are 10 different cases, and that none of their texts is inside a file of `prompts/`

**Expected output:** `uv run pytest` passes in a few seconds, even without the Internet.

### Stage 2: The starting point

- [ ] In `evaluate.py`, run the 10 cases with the version that you write in the command, `uv run evaluate.py triage_v1`. Use your `triage_batch`: you must evaluate the same code that Raquel uses
- [ ] Show the expected answer next to each mistake
- [ ] Save the score, the cost and the seconds of each case in `evals/triage_v1.json`

**Expected output:** the evaluation shown in the challenge, with your results. This is your baseline, the number that you have to improve.

### Stage 3: Why does it fail?

- [ ] In `evals/REPORT.md`, write a table with each mistake: its ID, what it answered, what you expected and a **label**

  | Label | What happens |
  | ----- | ------------ |
  | `hallucination` | It invents something that isn't in the ticket |
  | `truncation` | The answer is cut before it ends |
  | `refusal` | It refuses to answer something that is reasonable |
  | `format drift` | It doesn't respect the format that you asked for |
  | `stale knowledge` | It uses something that is no longer true |
  | `reasoning error` | It understood the ticket, and it applied the rules badly |

- [ ] In one sentence, write what the mistakes have in common

**Expected output:** you know what you want to fix **before** you touch the prompt.

### Stage 4: One change

- [ ] Copy `triage_v1.md` to `triage_v2.md`, and change **one single thing**. Write in the report what you expect to happen
- [ ] Don't copy a ticket of the golden set into the prompt. It would be like giving out the exam with the answers
- [ ] Evaluate `triage_v2`

**Expected output:** there are two files in `evals/`, and `triage_v1.md` hasn't changed.

### Stage 5: Compare and decide

- [ ] In `compare.py`, read the two saved files and show the table, the cases that were **fixed** and the ones that were **broken**
- [ ] Copy the table to `REPORT.md`, and write your decision in 3 to 5 sentences: which version you would use, which numbers support it and what you would try next

**Expected output:** the comparison shown in the challenge. You can repeat it as many times as you want, because it doesn't make any call.

### Stage 6: The summary, while it's being written

- [ ] In `summary.py`, read `output/triage.json` and ask the model for a summary in plain text, with its own prompt, `prompts/summary_v1.md`. Send it the triages, not the texts of the tickets
- [ ] Show each piece as soon as it arrives. This is how an answer in streaming is read:

  ```python
  stream = await client.chat.completions.create(model=model, messages=messages, stream=True)
  async for chunk in stream:
      if chunk.choices and chunk.choices[0].delta.content:
          print(chunk.choices[0].delta.content, end="", flush=True)
  ```

- [ ] Show how long the first piece took, and how long the complete answer took

**Expected output:** the text appears little by little, and the first time is shorter than the second one.

### Check your work

- [ ] Turn off the Internet, or write a wrong key: `uv run pytest` still passes
- [ ] In a test, change the expected priority of a case. The test fails. Then undo the change
- [ ] `uv run ruff check` and `uv run pyright` finish without errors

⚠️ **IMPORTANT:** Don't change the expected answers so the score goes up. If you don't agree with one, explain it in your report: it's a very good conversation to have with Raquel.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: Does `triage_v1` get 10 out of 10? Then look for the same result at a lower price: remove something from the prompt and check if it still gets them right.
>
> Note: With 10 cases, one more or one less can be chance. If the difference is that small, say it in your decision.
>
> Note: Each evaluation makes between 10 and 30 calls. You need two. If something fails in `compare.py`, you don't have to evaluate again.

---

## ✅ What We Will Evaluate

- [ ] `uv run pytest` passes without calling the model, and covers the checks and the golden set
- [ ] `evals/` has the scores of the two versions, with the same 10 cases and the same model
- [ ] Between `triage_v1.md` and `triage_v2.md` there is only one change, and no ticket of the golden set
- [ ] `REPORT.md` has a label for each mistake, the table of the two versions and a decision that uses its numbers
- [ ] The summary is shown in streaming, with the time to the first piece and the total time
- [ ] The key and `.env` aren't in the repository

> Note: Keeping `triage_v1` is a correct decision if the numbers support it.

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `feature/measured-triage` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The comparison table and your decision
   - The change that you made in the prompt, in one sentence
   - The two times of your summary
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too. Check also that `.env` isn't in the list of files.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
