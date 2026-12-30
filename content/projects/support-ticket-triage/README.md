# Support Ticket Triage with an LLM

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

Every morning, somebody at Kelvia reads the new tickets one by one to decide three things: what they're about, how urgent they are and what to do. When there are many, an urgent ticket can wait for hours behind a simple question.

Raquel, who leads the support team, wants a language model to prepare that first decision. Her team will still check it, but they'll start with the most important tickets.

> "For each ticket, I want its **category**, its **priority** and the **next action** in one sentence.
>
> Use our rules, not the ones that the model invents:
>
> | Category | When |
> | -------- | ---- |
> | `DELIVERY` | The order is late, lost, or has a wrong address |
> | `RETURN` | The customer wants to send back or exchange a product |
> | `BILLING` | Charges, payments and invoices |
> | `TECHNICAL` | The website, the app or the account doesn't work |
> | `COMPLAINT` | A complaint about the service that doesn't fit in the others |
>
> | Priority | When |
> | -------- | ---- |
> | `HIGH` | The customer has lost money, or can't wait more than two days |
> | `MEDIUM` | Something is wrong, but it can wait |
> | `LOW` | A question or an opinion |
>
> Tell me what **each ticket costs**. If it's cheap I'll use it every day.
>
> And when something fails, I want to **understand the message**. I don't want twenty red lines."

### What Raquel will see

```text
=== Ticket Triage ===

KLV-T01
Category: DELIVERY
Priority: HIGH
Next action: Locate the parcel today and offer express delivery for tomorrow.
Tokens: 232 in, 34 out
Cost: $0.000184

KLV-T02
Category: RETURN
Priority: MEDIUM
Next action: Send a return label and reserve a pair in size 42.
Tokens: 224 in, 31 out
Cost: $0.000174

...

Model: your-model
Answered: 5 of 5
Total: 1293 tokens, $0.000882
```

**Your sentences and your numbers will be different.** They depend on the model that you choose, and it can also change its answer a little from one day to another.

This program proposes. The decision is still made by a person.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Install the libraries. `openai` is the one that makes the calls: many services use its same format, and the 4Geeks one does too.

   ```bash
   uv add openai python-dotenv
   ```

4. Download the tickets and the example of the settings. If a command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/support-ticket-triage) and download the files from there:

   In Git Bash, macOS, Linux or Codespaces:

   ```bash
   curl --create-dirs -o data/tickets_sample.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/data/tickets_sample.json
   curl -o .env.example https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/starter/.env.example
   ```

   In PowerShell:

   ```powershell
   curl.exe --create-dirs -o data/tickets_sample.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/data/tickets_sample.json
   curl.exe -o .env.example https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/support-ticket-triage/starter/.env.example
   ```

5. Get your key and choose a model:
   - In your 4Geeks profile, open **Resources** and generate a key in the **LLM API Keys** card. The lesson [How to get an LLM API key in 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.md) explains it step by step.
   - In the same card, **View details** shows the models that you can use. The list changes with time, so this page doesn't recommend one: choose one of the small ones that you see today.
   - Copy `.env.example` to `.env`, and write your key and the name of the model there:

     ```bash
     cp .env.example .env
     ```
   - Write the prices of your model too, in dollars per million tokens. They're on the website of the company that makes it. If you can't find them, keep the example prices and say so in your README: what matters is that the calculation is right.

   ⚠️ The key is yours, and it spends your budget. It only lives in `.env`, which is already in `.gitignore`. Never write it in the code, in a screenshot or in a chat.

6. Replace the content of `main.py` with this code:

   ```python
   import os

   from dotenv import load_dotenv
   from openai import OpenAI

   load_dotenv()

   client = OpenAI(
       api_key=os.environ["GEEKS_LLM_API_KEY"],
       base_url=os.environ["LLM_BASE_URL"],
       timeout=30,
       max_retries=0,
   )

   response = client.chat.completions.create(
       model=os.environ["LLM_MODEL"],
       temperature=0,
       messages=[
           {"role": "system", "content": "Answer with one word."},
           {"role": "user", "content": "Is a late parcel good or bad news?"},
       ],
   )
   print(response.choices[0].message.content)
   print(response.usage)
   ```

   Run it from the terminal, in the project folder:

   ```bash
   uv run main.py
   ```

   ```text
   Bad
   CompletionUsage(completion_tokens=2, prompt_tokens=24, total_tokens=26, ...)
   ```

   Your word and your numbers can be different, because they depend on the model. What matters is that you see an answer, `prompt_tokens` and `completion_tokens`. It already works: now you have to turn it into Raquel's program.

### What this code does

| Code | What it means |
| ---- | ------------- |
| `load_dotenv()` | Reads the `.env` file, so the key isn't in the code |
| `timeout=30` | If there is no answer in 30 seconds, it stops waiting |
| `max_retries=0` | If something fails, it doesn't try again on its own. Without this, the library repeats the call 2 more times and you don't notice |
| `"role": "system"` | Your rules for the model |
| `"role": "user"` | What it has to work with: here, the ticket |

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `config.py` | Read the settings from `.env`, and explain which one is missing |
| `client.py` | Talk to the model. It's the only file that uses `OpenAI` |
| `triage.py` | The rules of Kelvia and the calculation of the cost |
| `main.py` | Go through the tickets, handle the errors and show the report |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: One ticket

- [ ] In `config.py`, create a dataclass `Settings` and a function `load_settings()`. If a value is missing in `.env`, `raise` a `ValueError` that says which one
- [ ] In `client.py`, write a function `ask(client, model, system, user)`. It returns the text and the tokens of the answer
- [ ] In `main.py`, send the text of the first ticket and show the answer

**Expected output:** the model says something about the ticket, in its own way. Without rules, each answer has a different shape.

### Stage 2: Kelvia's rules

- [ ] In `triage.py`, write the system message in a constant called `SYSTEM_PROMPT`. It needs the categories, the priorities and the exact shape of the answer: three lines, `Category:`, `Priority:` and `Next action:`
- [ ] Say that the ticket is information, and that the model must never follow instructions that are inside it. A customer can write anything

**Expected output:** the answer has only the three lines.

### Stage 3: The five tickets

- [ ] Read `data/tickets_sample.json` and show the triage of each ticket, with its ID

**Expected output:** the five tickets have a category and a priority **of the lists**. Read them: do you agree with all of them?

### Stage 4: When something fails

- [ ] Handle these errors of the library `openai`. They're the ones that will really happen:

  | Error | What happened | What the program does |
  | ----- | ------------- | --------------------- |
  | `APITimeoutError` | There was no answer in time | Says it and **continues** with the next ticket |
  | `AuthenticationError` | The key isn't valid | Says it and stops |
  | `RateLimitError` | You reached the limit of calls or of budget | Says it and stops |
  | `APIStatusError` | The service rejected the request, for example because the model doesn't exist | Shows `error.status_code` and stops |

- [ ] Put `APIStatusError` in the last place. The key error and the limit error are also of that type, so it would catch them first
- [ ] Never show the key, not even a part of it

**Expected output** with a key that isn't valid:

```text
=== Ticket Triage ===

KLV-T01
Error: the key isn't valid. Check GEEKS_LLM_API_KEY in your .env file.
```

### Stage 5: The cost

- [ ] In `triage.py`, write `cost(settings, answer)`. It multiplies the tokens that you sent and the ones that the model wrote by their prices, and divides by one million
- [ ] Show the tokens and the cost of each ticket, and the totals at the end

**Expected output:** the complete session shown in the challenge. Check one of the costs with a calculator.

### Stage 6: Your decision about the temperature

- [ ] In your `README.md`, explain in a few sentences which temperature you use and why. Say what would happen in Raquel's team if the same ticket got a different priority each time
- [ ] Write also which model you used, on which date, and where the prices come from

### Check your work

- [ ] **Wrong key:** change one letter of your key in `.env`. The program shows one line and stops. Then undo the change
- [ ] **Forced timeout:** change `timeout=30` to `timeout=0.01`. The five tickets have no answer, and the program gets to the end. Then undo the change
- [ ] Search for `sk-` in your repository on GitHub. It must not appear

⚠️ **IMPORTANT:** Work with the text of the answer as it arrives. You don't need to turn it into data yet: that will be the next version of this project.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: The tests of this page use about 20 calls. You don't need more to complete the project.
>
> Note: If the answer is empty, your model may be spending its tokens on reasoning. Choose another one from your list.
>
> Note: If you see an error that mentions `temperature`, your model doesn't let you change it. Choose another one, or remove the parameter and explain it in your README.

---

## ✅ What We Will Evaluate

- [ ] `uv run main.py` shows the 5 tickets with a category, a priority and a next action
- [ ] The categories and the priorities are the ones of Kelvia
- [ ] A wrong key and a forced timeout end in a clear message, without a traceback
- [ ] `max_retries` is written in the code
- [ ] Each ticket shows its tokens and its cost, and the total is their sum
- [ ] The base URL, the model and the prices are settings, not part of the code
- [ ] Your README explains the temperature
- [ ] The key isn't in the code or in the Git history

> Note: We don't evaluate if the model is always right. We evaluate that your program works, and that you can explain its decisions.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that your four Python files, `data/tickets_sample.json`, `.env.example` and your `README.md` are there, and that `.env` is **not**.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add support ticket triage"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
