# Structured Ticket Triage with Pydantic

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

> 📌 This project continues your **Support Ticket Triage**. You'll work in the same repository, in a new branch.

Raquel's team has used your program for a week. They like it so much that they want to connect it to the ticket system. And there the problems start: a program can't read three lines of text that sometimes change their shape.

One day the category arrived as `Delivery / Shipping`. Another day, the answer started with "Sure! Here's the triage". For a person it's the same. For a program, it's an error.

> "I need **data**, not text. Always the same four fields: category, priority, a **summary** and the next action.
>
> If the model answers badly, **let it correct itself**. But don't insist forever: after three attempts, mark the ticket as `needs_review` and somebody will read it.
>
> My team wants to improve the **instructions** of the model without touching the code. Put them in their own file.
>
> And if we change them, I want to know **which version** decided each ticket.
>
> There are 8 tickets here. Don't make me wait for them one by one, but **three at a time, at most**."

### What Raquel will see

```text
=== Ticket Triage v2 ===
Prompt: triage_v1 | Model: your-model

KLV-B01 | DELIVERY | HIGH | Send the correct glasses with express delivery today.
KLV-B02 | RETURN | LOW | Explain the return period for unopened products.
KLV-B03 | BILLING | LOW | Send last month's invoice with the company tax number.
...
KLV-B08 | COMPLAINT | MEDIUM | Assign one person to read the history and call back.

Valid: 8 of 8
Attempts: 9
Total cost: $0.001863

Saved in output/triage.json. Details in logs/triage.jsonl
```

This is one ticket in `output/triage.json`:

```json
{
  "ticket_id": "KLV-B02",
  "status": "valid",
  "triage": {
    "category": "RETURN",
    "priority": "LOW",
    "summary": "The customer asks how long they have to return a jacket.",
    "next_action": "Explain the return period for unopened products."
  },
  "attempts": 1,
  "cost": 0.000195,
  "seconds": 0.35
}
```

And this is a part of `logs/triage.jsonl`. The first answer wasn't valid, and the second one was:

```json
{"time": "2026-12-28T17:17:47", "ticket_id": "KLV-B06", "prompt_version": "triage_v1", "model": "your-model", "attempt": 1, "input_tokens": 268, "output_tokens": 32, "cost": 0.000198, "seconds": 0.31, "result": "invalid"}
{"time": "2026-12-28T17:17:47", "ticket_id": "KLV-B06", "prompt_version": "triage_v1", "model": "your-model", "attempt": 2, "input_tokens": 394, "output_tokens": 33, "cost": 0.000263, "seconds": 0.31, "result": "valid"}
```

**Your sentences and your numbers will be different.** What can't change is the shape of the data.

---

## 🌱 How to Start the Project

1. Open **your** copy of the Support Ticket Triage repository, on your computer or in Codespaces. If you didn't finish that project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of its [reference solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage/.learn/solution).

2. Update `main` and create the branch for this project:

   ```bash
   git switch main
   git pull
   git switch -c feature/structured-triage
   ```

3. Install Pydantic, and the tools that check your code:

   ```bash
   uv add openai python-dotenv pydantic
   uv add --dev ruff pyright
   ```

4. Download the new tickets. If the command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage-structured) and download the file from there:

   In Git Bash, macOS, Linux or Codespaces:

   ```bash
   curl --create-dirs -o data/tickets_batch.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-structured/data/tickets_batch.json
   ```

   In PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/tickets_batch.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage-structured/data/tickets_batch.json
   ```

5. Check your `.env`. It's the same as in the previous project: your key, the URL, the model and its prices. If you're starting on another computer or in a new Codespace, create it again: it isn't in GitHub, and that's how it should be. The models that you can use are in your 4Geeks profile, in **Resources → LLM API Keys → View details**. If the one that you used is no longer there, choose another one. The lesson [How to get an LLM API key in 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.md) explains it.

6. Add this line to `.gitignore`. The logs belong to each computer, not to the repository:

   ```text
   logs/
   ```

7. Add this at the end of `pyproject.toml`. They're the rules that your code must follow:

   ```toml
   [tool.ruff.lint]
   select = ["E", "F", "I", "N", "D"]
   ignore = ["D100", "D104"]

   [tool.ruff.lint.per-file-ignores]
   "tests/*" = ["D"]

   [tool.ruff.lint.pydocstyle]
   convention = "google"
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `prompts/triage_v1.md` | The instructions for the model. The number is its version |
| `prompt_files.py` | Read a prompt by its version |
| `models.py` | The Pydantic models |
| `client.py` | Talk to the model, now with `AsyncOpenAI` |
| `triage.py` | Validate the answers, try again and process the batch |
| `call_log.py` | Write one line for each call |
| `main.py` | Run the batch, show the report and save the result |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: The prompt leaves the code

- [ ] Move `SYSTEM_PROMPT` to `prompts/triage_v1.md`. No instruction for the model can stay in a `.py` file
- [ ] In `prompt_files.py`, write `load_prompt("triage_v1")`. It returns the text and the version

**Expected output:** the program does the same as before. Somebody who doesn't know Python can now read and change the instructions.

### Stage 2: From text to data

- [ ] In `models.py`, create `TicketTriage`:

  | Field | Rule |
  | ----- | ---- |
  | `category` | Only the five categories of Kelvia |
  | `priority` | Only `LOW`, `MEDIUM` or `HIGH` |
  | `summary` | A text of 1 to 200 characters |
  | `next_action` | A text of 1 to 200 characters |

- [ ] In the prompt, ask for a JSON object with those four fields and without any other text. Ask it also not to include names, emails or phone numbers
- [ ] In `triage.py`, write `read_answer(text)`. It returns a `TicketTriage`, or lets the `ValidationError` out. If the JSON has text around it, keep only the part from the first `{` to the last `}`

**Expected output:** `read_answer` accepts a JSON object that comes after "Sure!", and rejects the category `Delivery`.

### Stage 3: Another chance, with a limit

- [ ] When an answer isn't valid, call the model again with the complete conversation: your messages, its answer with the role `assistant`, and the error of Pydantic with the role `user`
- [ ] The message that asks it to correct the answer is also an instruction: save it in `prompts/retry_v1.md`
- [ ] Make 3 attempts at most. Then the ticket stays as `needs_review`, without a triage, and the batch continues
- [ ] A timeout also counts as an attempt

**Expected output:** no ticket stops the program, and no ticket gets more than 3 calls.

### Stage 4: What happened in each call

- [ ] In `call_log.py`, add one line of JSON to `logs/triage.jsonl` for **each call**, with the fields of the example
- [ ] A failed attempt also costs money: add it to the cost of the ticket
- [ ] The log can't have the key or the text of the ticket. A customer could have written anything there

**Expected output:** if a ticket needed two attempts, it has two lines.

### Stage 5: Three at a time

- [ ] Change `OpenAI` to `AsyncOpenAI`. It receives the same parameters, and its calls need `await`
- [ ] Process the 8 tickets with `asyncio.gather` and an `asyncio.Semaphore(3)`
- [ ] Save the results in `output/triage.json`, in the order of the tickets, and show the report

**Expected output:** the complete session shown in the challenge.

### Stage 6: Clean code

- [ ] Fix everything that `uv run ruff check` and `uv run pyright` find

**Expected output:** `All checks passed!` and `0 errors`.

### Check your work

- [ ] **Force a mistake:** in `models.py`, change `DELIVERY` to `SHIPPING`, without touching the prompt. In the log, you'll see tickets with several attempts. Some will be corrected and others can end in `needs_review`. Then undo the change
- [ ] **Wrong key:** the program still shows one line and stops. If you also see a `RuntimeWarning` some of the times, it isn't an error of yours: the program stopped while other calls were starting
- [ ] Search for "You classify" in your `.py` files. It must not appear

⚠️ **IMPORTANT:** Validate the answers with Pydantic. Some services can force the format of the answer, but not all the models of your list allow it. This way, your program works with any of them.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: A semaphore limits how many calls there are **at the same time**, not how many you make per minute. If you see the error of the limit, wait a minute, or lower it to 1.
>
> Note: A valid answer isn't always a right one. `RETURN` can be a valid category and be the wrong one. You'll measure that in the next project.
>
> Note: Each complete run makes between 8 and 24 calls. While you develop, use only the first two tickets.

---

## ✅ What We Will Evaluate

- [ ] The 8 tickets end as `valid`. One that ends as `needs_review` doesn't count
- [ ] All the instructions for the model are in `prompts/`, and there is no secret or customer data in them
- [ ] An answer that isn't valid gets another attempt with its error, up to 3 in total
- [ ] Each line of the log has the version of the prompt, the model, the attempt, the tokens and the cost
- [ ] There are never more than 3 calls at the same time
- [ ] `uv run ruff check` and `uv run pyright` finish without errors
- [ ] The key, the logs and `.env` aren't in the repository

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `feature/structured-triage` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The complete output of the 8 tickets
   - Two lines of your log: a call that was valid and one that wasn't. If all of them were valid, use the ones of the forced mistake
   - One sentence: what would you change in the prompt first, and why?
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too. Check also that `.env` isn't in the list of files.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge the Pull Request into `main`. The next project of this series starts there.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
