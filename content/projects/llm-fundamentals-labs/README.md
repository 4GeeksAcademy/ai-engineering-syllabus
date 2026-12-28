# LLM Fundamentals Labs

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

You're going to put a language model inside a program. Before you do it, you need to answer some questions that seem easy:

- How much does a call cost?
- Why does it answer something different each time?
- Why did it forget what I told it at the beginning?
- How can an answer be so well written, and be wrong?

You won't read the answers here. You'll do **six small labs** and measure them yourself.

They all work the same way: **first you write your prediction, then you run the code, and then you compare.** A wrong prediction is the most useful result, because it shows you something that you believed and that wasn't true.

| Lab | Question | Calls to the model |
| --- | -------- | ------------------ |
| 1. Tokens | What does the model count, if it doesn't count words? | 2 |
| 2. Temperature | How much does the answer change if I repeat the question? | 10 |
| 3. Context budget | What gets lost in a long conversation? | 0 |
| 4. Cost | How much is one call, and how much is a month? | 0 |
| 5. Failures | What types of wrong answers are there? | 0 |
| 6. Which model? | Do I need the biggest one? | 0 |

You have **20 calls** for all of it. The labs use 12, and the other 8 are for your own experiments.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **GitHub Codespaces (recommended):** click _Code → Codespaces → Create codespace on main_. Everything is already installed.
   - **On your computer:** [install uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Install the libraries:

   ```bash
   uv add openai tiktoken python-dotenv
   ```

4. Download the material. If a command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/llm-fundamentals-labs/starter) and download the files from there:

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/llm-fundamentals-labs/starter/{llm.py,LABS.md,.env.example}"
   curl --create-dirs -o "data/#1.json" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/llm-fundamentals-labs/starter/data/{conversation,prices,answers}.json"
   ```

   | File | What it is |
   | ---- | ---------- |
   | `llm.py` | The function that asks the model. It's already written: don't change it |
   | `LABS.md` | Your report: predictions, results and conclusions |
   | `data/` | The data of labs 3, 4 and 5 |

5. Get your key and choose a model:
   - In your 4Geeks profile, open **Resources** and generate a key in the **LLM API Keys** card. The lesson [How to get an LLM API key in 4Geeks](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/lessons/how-to-get-llm-api-key-4geeks/how-to-get-llm-api-key-4geeks.md) explains it step by step.
   - In the same card, **View details** shows the models that you can use. The list changes with time, so this page doesn't recommend one: choose one of the small ones that you see today.
   - Copy `.env.example` to `.env`, and write your key and the name of the model there:

     ```bash
     cp .env.example .env
     ```

   ⚠️ The key is yours, and it spends your budget. It only lives in `.env`, which is already in `.gitignore`. Never write it in the code, in a screenshot or in a chat.

6. Check that everything works. Replace the content of `main.py` with this, and run it with `uv run main.py`. It uses one of your 20 calls:

   ```python
   from llm import ask

   reply = ask("Say hello in three words.", lab="0")
   print(reply.text)
   print(reply.input_tokens, reply.output_tokens)
   ```

   You'll see a greeting and two numbers: the tokens that you sent and the ones that the model wrote.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Write each lab with code in its own file. In all of them, **complete your prediction in `LABS.md` before you run anything**.

### Lab 1: Tokens

A model doesn't read letters or words. It reads **tokens**: pieces of text that can be a word, a part of a word or a symbol. You pay for them, and the limits are measured in them.

- [ ] In `lab1_tokens.py`, count the characters, the words and the tokens of these four texts:

  ```python
  TEXTS = {
      "English": "The order arrived two days late and the box was open.",
      "Spanish": "El pedido llegó dos días tarde y la caja estaba abierta.",
      "Code": "for order in orders: print(order['id'], order['total'])",
      "Emojis": "📦😡 2 days late!!! 😭😭",
  }
  ```

- [ ] `tiktoken` counts the tokens on your computer, without calling the model:

  ```python
  encoding = tiktoken.get_encoding("o200k_base")
  tokens = len(encoding.encode("Hello, world"))
  ```

- [ ] Ask the model two times, with the prompt `Answer only with the word ok.` followed by the text in English and then by the text in Spanish. Compare your local count of the **complete prompt** with `reply.input_tokens`

**Expected output:** the text with emojis is less than half as long as the others, and it doesn't need fewer tokens. And the two counts of the same prompt are **not** the same. In `LABS.md`, explain why.

> Note: Each family of models divides the text in its own way, and `o200k_base` is only one of them. The service also adds some tokens that you don't see, to separate the messages. That's why the local count is an estimate, and the one of the service is the one that you pay.
>
> Note: The first time, `tiktoken` downloads its vocabulary. You need the Internet even if you don't call the model.

### Lab 2: Temperature

- [ ] In `lab2_temperature.py`, send this prompt 5 times with temperature 0 and 5 times with temperature 1. Count how many **different** answers there are in each group:

  ```text
  Invent a name for a coffee shop that is run by cats. Answer only with the name.
  ```

- [ ] In `LABS.md`, write in which task you would use each temperature, and why

**Expected output:** normally, there are more different answers with 1 than with 0. With 0 there can also be more than one: it reduces the changes, but it doesn't promise that they disappear.

> Note: If you see an error that mentions `temperature`, your model doesn't let you change it. Choose another one from your list.

### Lab 3: Context budget

A model doesn't remember anything. In each call, the program sends the conversation again. When it no longer fits, something has to stay out.

- [ ] In `lab3_context.py`, read `data/conversation.json`. Each message says how many tokens it has
- [ ] Write `fit(messages, budget)`. It always keeps the first message, the `system` one, and then the most recent ones that fit. It stops at the first one that doesn't fit, and returns them in their original order
- [ ] Try it with 200 and with 400 tokens

**Expected output:** with 400 tokens, all 8 messages fit. With 200, only 4 fit. Look at the last question of the customer, and at which message has the answer.

### Lab 4: Cost

An assistant receives 800 questions a day, 30 days a month. In each call, it sends 600 tokens and the model writes 150.

- [ ] In `lab4_cost.py`, write `call_cost(input_tokens, output_tokens, price)`. The prices of `data/prices.json` are in dollars **per million tokens**, and they're invented
- [ ] Show the cost of one call and of one month with each of the three models

**Expected output:** one month with the model `Small` costs $2.88.

### Lab 5: Failures

`data/answers.json` has 12 answers that are wrong. Read each one with its question and its facts, and give it **one** of these labels:

| Label | What happens |
| ----- | ------------ |
| `hallucination` | It invents something that doesn't exist, or that isn't in the text |
| `truncation` | The answer is cut before it ends |
| `refusal` | It refuses to answer something that is reasonable |
| `format drift` | The content is right, but it doesn't respect the format that you asked for |
| `stale knowledge` | What it says was true, but it has changed |
| `reasoning error` | It has the correct data, and it reaches a wrong conclusion |

- [ ] Write the 12 labels in `LABS.md`, exactly as they are in the table, with a reason in a few words

**Expected output:** each label appears two times. Learn them well: you'll use the same ones to measure your own programs.

### Lab 6: Which model?

There are four options. The cheapest one is the first:

| Option | When it's useful |
| ------ | ---------------- |
| No model | There is an exact rule. Normal code is faster, it's free, and it never invents |
| Small model | Short and simple tasks, many times or with little waiting |
| Large model | Long texts, nuances, or tasks where the quality of the writing matters |
| Reasoning model | Problems with several steps that depend on each other. It's slower, and it also charges for what it thinks |

- [ ] Choose an option for each case, and explain it in one sentence in `LABS.md`:

  | Case | Task |
  | ---- | ---- |
  | A | Add the taxes to 5,000 prices |
  | B | Say if each of 20,000 short reviews a day is positive or negative |
  | C | Write a proposal for an important customer from a 10-page document |
  | D | Organize the shifts of 30 people with 12 restrictions, and explain each decision |
  | E | Check that an email address has an `@` |
  | F | Detect the language of each message in a chat, without making the customer wait |

### Your note

- [ ] At the end of `LABS.md`, write half a page: which prediction was the most wrong, what you learned from it, and what you'll check before you trust an answer

⚠️ **IMPORTANT:** Use only what you have learned so far. The function that calls the model is already written: here you're not evaluated on how you connect to it, but on what you understand about its answers.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: Is one of your calls repeated by mistake? The log counts it too. If you reach 20, use the results that are in `logs/calls.jsonl`.

---

## ✅ What We Will Evaluate

- [ ] `LABS.md` is complete, with a prediction in labs 1 to 4
- [ ] The files of labs 1 to 4 work with `uv run`, and their results match the ones in `LABS.md`
- [ ] `fit` returns 4 messages with 200 tokens and 8 with 400
- [ ] The 12 labels use the exact names of the table
- [ ] Each choice of lab 6 has a reason
- [ ] `logs/calls.jsonl` has between 10 and 20 calls
- [ ] The key isn't in the repository

> Note: A wrong prediction doesn't lower your evaluation. A prediction that was changed after seeing the result doesn't teach you anything.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that `LABS.md`, your four labs and `logs/calls.jsonl` are there, and that `.env` is **not**.

   ```bash
   git add .
   git commit -m "Complete the LLM labs"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **paper plane** button in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
