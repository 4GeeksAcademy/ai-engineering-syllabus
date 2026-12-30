# LLM Cost Estimator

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

Diego runs a small online bookstore. He wants to add a button that summarizes the reviews of each book with AI. Before building anything, his partner asked the question nobody could answer: "How much will it cost us every month?"

Companies that offer AI models charge by **tokens**, which are small pieces of text. The tokens you send are the **input**, and the tokens the model writes back are the **output**. Each one has its own price, given in dollars per **1 million tokens**.

This is what Diego asked you for:

> "I have two models in mind. I'll type how many tokens each call uses, how many calls we expect per day, and the prices of each model. I copy the prices from their web pages, because they change often, so don't store them in the program.
>
> Then show me a table with the cost **per call, per day and per month** for both models, and the difference between them. Count 30 days per month.
>
> One call can cost less than a cent. If I see $0.00 I'll think it's free, so show the cost per call with **6 decimals**. The rest, with 2.
>
> And if I type a negative number by mistake, tell me and ask me again. Zero is fine: some models only read text and write nothing."

### What Diego will see

This is the exact behavior he approved. Your program must show the same messages and the same numbers. The text after each colon is what Diego types. The borders of the table can look slightly different in your terminal.

**Session 1: a rejected number**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: -4
The number cannot be negative. Try again.
Output tokens per call: 4000
Calls per day: 200

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00
Model B, input price: 1.00
Model B, output price: 4.00

                LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃   Model B ┃ Difference ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Per call  │ $0.048150 │ $0.016500 │  $0.031650 │
│ Per day   │     $9.63 │     $3.30 │      $6.33 │
│ Per month │   $288.90 │    $99.00 │    $189.90 │
└───────────┴───────────┴───────────┴────────────┘
```

Look at the result: Model A is cheaper per input token, but it costs almost three times as much. The output was the expensive part.

**Session 2: a call that costs less than a cent**

```text
=== LLM Cost Estimator ===

Input tokens per call: 200
Output tokens per call: 50
Calls per day: 1000

Prices in dollars per 1 million tokens
Model A, input price: 0.10
Model A, output price: 0.40
Model B, input price: 0.25
Model B, output price: 1.20

                LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃   Model B ┃ Difference ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Per call  │ $0.000040 │ $0.000110 │  $0.000070 │
│ Per day   │     $0.04 │     $0.11 │      $0.07 │
│ Per month │     $1.20 │     $3.30 │      $2.10 │
└───────────┴───────────┴───────────┴────────────┘
```

### Five examples to check your calculations

| # | Input tokens | Output tokens | Calls per day | Model A prices (input / output) | Model B prices (input / output) | Month A | Month B |
| - | -----------: | ------------: | ------------: | ------------------------------- | ------------------------------- | ------: | ------: |
| 1 | 1200 | 300 | 1000 | 0.50 / 1.50 | 3.00 / 15.00 | $31.50 | $243.00 |
| 2 | 200 | 50 | 1000 | 0.10 / 0.40 | 0.25 / 1.20 | $1.20 | $3.30 |
| 3 | 8000 | 0 | 2000 | 0.02 / 0 | 0.13 / 0 | $9.60 | $62.40 |
| 4 | 500 | 4000 | 200 | 0.30 / 12.00 | 1.00 / 4.00 | $288.90 | $99.00 |
| 5 | 100000 | 2000 | 50 | 2.50 / 10.00 | 1.25 / 5.00 | $405.00 | $202.50 |

The prices are invented for this project.

Diego has a meeting with his partner tomorrow. Give him a number he can defend.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Create a file called `pricing.py` with this code:

   ```python
   TOKENS_PER_PRICE = 1_000_000


   def cost_of_tokens(tokens, price_per_million):
       return tokens * price_per_million / TOKENS_PER_PRICE
   ```

4. Open `main.py` and replace its content with this code:

   ```python
   from pricing import cost_of_tokens

   print("=== LLM Cost Estimator ===")
   print()
   input_tokens = int(input("Input tokens per call: "))
   input_price = float(input("Model A, input price: "))
   print()
   print(f"Input cost per call: ${cost_of_tokens(input_tokens, input_price):.6f}")
   ```

5. Run it from the terminal, in the project folder. It already works: it calculates the cost of the input tokens of one call.

   ```bash
   uv run main.py
   ```

   ```text
   === LLM Cost Estimator ===

   Input tokens per call: 500
   Model A, input price: 0.30

   Input cost per call: $0.000150
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Work in stages. Each one leaves you with a program that works, so test it before you continue.

When you finish, your project will have three modules, each with one job:

| File | Its job | Functions |
| ---- | ------- | --------- |
| `pricing.py` | All the calculations | `cost_of_tokens`, `cost_per_call`, `daily_cost`, `monthly_cost`, `cost_difference` |
| `display.py` | How the results look | `format_money` and the table |
| `main.py` | Ask for the data and call the other modules | **No calculations here** |

### Stage 1: The cost of one call

- [ ] Add `cost_per_call(input_tokens, output_tokens, input_price, output_price)` to `pricing.py`. Reuse `cost_of_tokens`
- [ ] Ask for the output tokens and the output price in `main.py`

**Expected output:**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: 4000

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00

Cost per call: $0.048150
```

### Stage 2: Days, months and negative numbers

- [ ] Add `daily_cost(cost_of_one_call, calls_per_day)` and `monthly_cost(cost_of_one_call, calls_per_day)` to `pricing.py`. Keep the 30 days in a constant with a name
- [ ] Create `display.py` with `format_money(amount, decimals=2)`, which returns text such as `$288.90`
- [ ] Reject negative numbers and ask again, as many times as needed. Write a function for this, so you don't repeat the loop for each question

**Expected output:**

```text
=== LLM Cost Estimator ===

Input tokens per call: 500
Output tokens per call: -4
The number cannot be negative. Try again.
Output tokens per call: 4000
Calls per day: 200

Prices in dollars per 1 million tokens
Model A, input price: 0.30
Model A, output price: 12.00

Cost per call: $0.048150
Cost per day: $9.63
Cost per month: $288.90
```

### Stage 3: The table

- [ ] Install `rich`, a library that draws tables in the terminal: `uv add rich`
- [ ] Try the example below in a separate file to see how a table works
- [ ] Write a function in `display.py` that shows the costs of Model A in a table

```python
from rich.console import Console
from rich.table import Table

table = Table(title="Fruit prices")
table.add_column("Fruit")
table.add_column("Price", justify="right")
table.add_row("Apple", "$0.50")
table.add_row("Mango", "$1.20")

Console().print(table)
```

```text
  Fruit prices
┏━━━━━━━┳━━━━━━━┓
┃ Fruit ┃ Price ┃
┡━━━━━━━╇━━━━━━━┩
│ Apple │ $0.50 │
│ Mango │ $1.20 │
└───────┴───────┘
```

`table` is a value that has its own functions, called with a dot. `add_column` creates a column and `add_row` adds a row, with one text for each column. `justify="right"` aligns the numbers to the right.

**Expected output**, with 1200 input tokens, 300 output tokens, 1000 calls per day and prices 0.50 and 1.50:

```text
    LLM cost estimate
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ Cost      ┃   Model A ┃
┡━━━━━━━━━━━╇━━━━━━━━━━━┩
│ Per call  │ $0.001050 │
│ Per day   │     $1.05 │
│ Per month │    $31.50 │
└───────────┴───────────┘
```

### Stage 4: The second model

- [ ] Ask for the prices of Model B. The tokens and the calls are the same for both models
- [ ] Add `cost_difference(cost_a, cost_b)` to `pricing.py`. The difference is never negative
- [ ] Show both models and the difference in the table

**Expected output:** the one in Session 1.

### Check your work

- [ ] Run sessions 1 and 2 and the five examples, and compare the results
- [ ] Open `main.py` and check that there are no calculations in it
- [ ] Write your own `README.md` for the project: what it does, how to run it and one example with its result

⚠️ **IMPORTANT:** Use only what you have learned so far: variables, conditionals, loops, functions, modules and `uv`. Files, lists and dictionaries are outside the scope of this project.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: If you type something that is not a number, such as `abc`, the program stops with an error. That is expected: handling that error is outside the scope of this project.

---

## ✅ What We Will Evaluate

- [ ] A fresh clone of the repository runs with `uv run main.py`, and `rich` is in `pyproject.toml`
- [ ] The five examples match to the cent
- [ ] Each calculation has its own function in `pricing.py`
- [ ] `main.py` has no calculations
- [ ] Negative numbers are rejected and asked again, and zero is accepted
- [ ] The cost per call shows 6 decimals, and the rest 2
- [ ] The table compares both models and shows the difference
- [ ] The project has a `README.md` with one example

> Note: Text that is not a number and the borders of the table are not evaluated.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that `main.py`, `pricing.py`, `display.py`, `pyproject.toml`, `uv.lock` and your `README.md` are there.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add LLM cost estimator"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
