# Console Shop Checkout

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

Marta runs a small neighborhood shop. Her cash register broke last week, so she has been adding up purchases by hand on a notepad. Twice she forgot the discount she promises on large purchases, and once she gave it to someone who had not spent enough. At closing time she also has to add up every ticket again to find out how the day went.

A new register is on its way. Until it arrives, she has an old laptop on the counter and needs a program she can use from the terminal. She types the prices, and the program does the math.

This is how she described her work to you:

> "I serve one customer at a time. I type the price of each item, one by one, and when the customer has nothing else I type `done`. Then I want the receipt: how many items, the subtotal, the discount and the total.
>
> If a purchase goes **over $100**, I take 10% off the whole purchase. Exactly $100 is not over $100, so no discount there. I want to see the discount line on every receipt, even when it is zero.
>
> Sometimes my finger slips and I type a zero or a negative price. Don't count it: tell me and ask me again.
>
> I work in short shifts of **5 customers at most**. If I want to close earlier, I type `quit` when you ask me about the next customer. Then show me how the shift went."

There is one more thing you noticed while watching her work: some people come to the counter and leave without buying anything. Marta types `done` straight away. That person uses one of the 5 turns, but gets no receipt and does not count as a customer served.

### What Marta will see

The sessions below are the exact behavior she approved. Your program must show the same messages and the same numbers. The text after each colon is what the cashier types; when nothing appears after `quit to close):`, she just pressed Enter.

**Session 1: rejected prices, and closing early with `quit`**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 12.50
Item 2 price (or done): 0
Price must be greater than zero. Try again.
Item 2 price (or done): -3
Price must be greater than zero. Try again.
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 20.25
Item 2 price (or done): done

--- Receipt: customer 2 ---
Items: 1
Subtotal: $20.25
Discount: $0.00
Total: $20.25

Customer 3 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 3
Grand total: $40.00
Average per customer: $20.00
```

**Session 2: exactly $100, over $100, and a customer who buys nothing**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.00
Discount: $0.00
Total: $100.00

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 2 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 4 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 4
Grand total: $190.18
Average per customer: $95.09
```

**Session 3: a full shift that closes by itself after 5 turns**

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 15.00
Item 2 price (or done): 4.50
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.50
Discount: $0.00
Total: $19.50

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 80
Item 2 price (or done): 45.50
Item 3 price (or done): done

--- Receipt: customer 2 ---
Items: 2
Subtotal: $125.50
Discount: $12.55
Total: $112.95

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): 9.99
Item 2 price (or done): done

--- Receipt: customer 3 ---
Items: 1
Subtotal: $9.99
Discount: $0.00
Total: $9.99

Customer 4 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 5 of 5 (Enter to start, quit to close):
Item 1 price (or done): 30
Item 2 price (or done): 22.75
Item 3 price (or done): done

--- Receipt: customer 5 ---
Items: 2
Subtotal: $52.75
Discount: $0.00
Total: $52.75

=== Day summary ===
Customers served: 4
Items sold: 7
Grand total: $195.19
Average per customer: $48.80
```

If Marta types `quit` before the first customer, there is no average to calculate:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 0
Items sold: 0
Grand total: $0.00
Average per customer: not available (no customers served)
```

### Good to know: computers and cents

Python stores decimal numbers with a tiny margin of error. It is almost always invisible, but it matters when you compare money. For example, `89.92 + 9.04 + 1.04` should be exactly 100, but Python gets a number slightly above it, and your program could give a discount that Marta never promised.

`round(amount, 2)` gives you the amount rounded to 2 decimals. Use it if you want to protect your program from this. It is a hint, not a requirement.

Marta opens again tomorrow morning. Give her a register she can trust.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Open `main.py` and replace its content with this starter code. It already runs: it prints the receipt of a customer who has not bought anything yet.

   ```python
   MAX_CUSTOMERS = 5
   DISCOUNT_THRESHOLD = 100.00
   DISCOUNT_RATE = 0.10

   print("=== Console Shop Checkout ===")

   # This customer starts with nothing
   item_count = 0
   subtotal = 0.0
   discount = 0.0

   # Stage 1: read the prices here

   total = subtotal - discount

   print()
   print("--- Receipt: customer 1 ---")
   print(f"Items: {item_count}")
   print(f"Subtotal: ${subtotal:.2f}")
   print(f"Discount: ${discount:.2f}")
   print(f"Total: ${total:.2f}")
   ```

4. Run it from the terminal, in the project folder:

   ```bash
   uv run main.py
   ```

   You'll see this receipt:

   ```text
   === Console Shop Checkout ===

   --- Receipt: customer 1 ---
   Items: 0
   Subtotal: $0.00
   Discount: $0.00
   Total: $0.00
   ```

`uv` is the tool that runs your program with the right version of Python. For now this command is all you need; you will learn how it works in the next class.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Work in stages. Each one leaves you with a program that runs, so test it before you go on. You can move and change the starter code as your program grows.

### Stage 1: One customer

- [ ] Read item prices one by one until the cashier types `done`
- [ ] Show the number of items and the subtotal, with 2 decimals

**Expected output.** With two items, you should see:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 12.50
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75
```

### Stage 2: Wrong prices

- [ ] Reject any price of zero or less, show the message, and ask for the same item again

**Expected output.** With a zero and a negative price, you should see:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 12.50
Item 2 price (or done): 0
Price must be greater than zero. Try again.
Item 2 price (or done): -3
Price must be greater than zero. Try again.
Item 2 price (or done): 7.25
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $19.75
Discount: $0.00
Total: $19.75
```

### Stage 3: The discount

- [ ] Apply the 10% discount only when the subtotal is over $100
- [ ] Show the discount and the total on every receipt, with 2 decimals

**Expected output.** With a purchase over $100, you should see:

```text
=== Console Shop Checkout ===
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18
```

### Stage 4: The whole shift

- [ ] Before each customer, ask whether to start or close: Enter starts, `quit` closes the register
- [ ] Serve 5 turns at most, then close without asking again
- [ ] Make sure each receipt includes only the items of that customer

**Expected output.** With two customers, you should see one receipt for each. The second one starts from zero:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): 8.50
Item 2 price (or done): done

--- Receipt: customer 2 ---
Items: 1
Subtotal: $8.50
Discount: $0.00
Total: $8.50

Customer 3 of 5 (Enter to start, quit to close): quit
```

### Stage 5: Summary and special cases

- [ ] Show customers served, items sold, grand total and average per customer, with 2 decimals in the amounts
- [ ] Calculate the grand total and the average after discounts
- [ ] Skip the receipt when the customer has no items
- [ ] Show the "not available" message instead of the average when nobody was served

**Expected output.** With a customer who buys nothing, you should see the complete program:

```text
=== Console Shop Checkout ===

Customer 1 of 5 (Enter to start, quit to close):
Item 1 price (or done): 60
Item 2 price (or done): 40.20
Item 3 price (or done): done

--- Receipt: customer 1 ---
Items: 2
Subtotal: $100.20
Discount: $10.02
Total: $90.18

Customer 2 of 5 (Enter to start, quit to close):
Item 1 price (or done): done
No items. No receipt for this customer.

Customer 3 of 5 (Enter to start, quit to close):
Item 1 price (or done): 8.50
Item 2 price (or done): done

--- Receipt: customer 3 ---
Items: 1
Subtotal: $8.50
Discount: $0.00
Total: $8.50

Customer 4 of 5 (Enter to start, quit to close): quit

=== Day summary ===
Customers served: 2
Items sold: 3
Grand total: $98.68
Average per customer: $49.34
```

### Check your work

- [ ] Run the three sample sessions and compare your output with them, line by line
- [ ] Try `quit` before the first customer

⚠️ **IMPORTANT:** Use only what you have learned so far: variables, conversions, operators, f-strings, `input()`, `print()`, `if` / `elif` / `else`, `for` with `range`, `while`, `break` and `continue`. Do not write your own functions, and do not try to store all the prices: the receipt only needs how many items there were and how much they add up to.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: `input()` always gives you text. Think about what must happen first: checking for `done`, or turning the text into a number.
>
> Note: If the cashier types something that is not a number, such as `abc`, the program stops with an error. That is expected: handling that error is outside the scope of this project.

---

## ✅ What We Will Evaluate

- [ ] The program runs with `uv run main.py` and finishes without errors in the sample sessions
- [ ] Each customer ends when the cashier types `done`
- [ ] The register closes with `quit`, or by itself after 5 turns
- [ ] Zero and negative prices are rejected and never added to the receipt or the summary
- [ ] The discount is applied over $100, and not at exactly $100
- [ ] Receipts and summary match the sample sessions
- [ ] A customer without items gets no receipt and is not counted as served
- [ ] The summary works when no customer was served
- [ ] The program combines nested loops, conditionals, counters and accumulators, using only the topics listed above

> Note: Text that is not a number and the use of `round()` are not evaluated.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that `main.py` has your finished program.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add console shop checkout"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
