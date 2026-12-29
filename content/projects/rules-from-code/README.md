# Rules That Come from the Code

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

**Ruta Norte** is a library of bikes: its members take one for a week and then bring it back. Volunteers write its program, and since last month a coding agent helps them.

An agent starts each conversation knowing nothing about the project. That's why there is a file called `AGENTS.md`, which the agent reads before it works. Every time the agent did something strange, somebody added a rule. Now there are **40**, and Vera, who coordinates the volunteers, has a problem:

> "Rule 3 says that the prices go in cents. Rule 8 says that they go in euros. There's one that asks the agent to call somebody Captain. And the agent still does things that we don't want!
>
> I don't need more rules. I need **a few that are true, and that I can check**. If a change arrives, I want to read the rule, look at the change and say: met, or not met."

### The rule that Vera wants

| | Rule | Can you check it? |
| --- | --- | --- |
| ❌ | Write clean code | No. Each person understands something different |
| ❌ | Handle dates well | No. What is "well"? |
| ✅ | The loans receive the date as `today`. They never call `date.today()` | Yes. You look for `date.today()` in the change |

The second type doesn't come from your imagination. It comes from **reading the code**: something that the project already does well and has to continue, or something that it does badly and shouldn't be repeated.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **GitHub Codespaces (recommended):** click _Code → Codespaces → Create codespace on main_.
   - **On your computer:** clone it and open the folder in your editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Download the program of Ruta Norte. If a command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/rules-from-code/starter) and download the files from there:

   ```bash
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/{main.py,models.py,storage.py,loans.py,prices.py,messages.py,report.py,AGENTS.md,change.diff}"
   curl --create-dirs -o "data/#1.json" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/data/{bikes,loans}.json"
   curl --create-dirs -o "tests/test_loans.py" "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/rules-from-code/starter/tests/test_loans.py"
   ```

4. Check that everything works. You write the date, so everybody sees the same result:

   ```bash
   uv add --dev pytest
   uv run main.py 2027-03-15
   uv run python -m pytest
   ```

   ```text
   === Ruta Norte, 2027-03-15 ===
   RN-01 | City | AVAILABLE | 31.50 EUR a week
   ...
   Loans this month: 0
   ```

   The 4 tests pass.

5. Make a first commit with the program as you received it:

   ```bash
   git add .
   git commit -m "chore: add the Ruta Norte program"
   ```

You'll use the agent of your editor: Copilot in VS Code, or Cursor (now called Grok Build).

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

You'll deliver two files: `AGENTS.md`, with the new rules, and `REPORT.md`, with the reasons. **Don't change the Python code**: if you see something bad, write a rule so it doesn't happen again.

### Stage 1: Read before you ask

- [ ] Read the 7 modules and the test. They are short: around 200 lines in total
- [ ] In `REPORT.md`, write a table with at least **4 good practices** and **4 bad ones**. Each one has its file and its line

  | Good or bad | What it does | Where |
  | ----------- | ------------ | ----- |
  | Good | The loans receive the date, so the tests can choose it | `loans.py`, `days_late` |

- [ ] When you have your list, ask the agent for its own: `Read the Python files. List the practices that a new person should copy and the ones that they shouldn't. Give me the file and the line of each one. Don't change anything.`
- [ ] Open each place that it mentions. Add to your table what is true, and write one thing that the agent said and that you didn't accept, with the reason

**Expected output:** a table in which each row can be checked in less than a minute.

> Note: Where can you start? In March there are 3 loans in `data/loans.json`, but the program says `Loans this month: 0`. No error appears. Why?

### Stage 2: Eight rules

- [ ] Turn your table into **8 rules**: at least 3 that protect something good, and at least 3 that avoid repeating something bad. The one of `today` is the example, so it doesn't count
- [ ] For each one, write in `REPORT.md` where it comes from and what a person has to look for in a change

  | Rule | It comes from | What to look for |
  | ---- | ------------- | ---------------- |
  | The loans receive the date as `today`. They never call `date.today()` | `loans.py`, `days_late` | `date.today()` in a line that starts with `+` |

- [ ] Read each rule again with this list. If one answer is "no", rewrite it. The examples are from another program, one of recipes:

  | Question | ❌ | ✅ |
  | -------- | --- | --- |
  | Can two people reach the same answer? | Use good names | The names of the functions that save something start with `save_` |
  | Does it name something of the project? | Organize the files well | The recipes are only read in `recipes.py` |
  | Does it say what to do, and not only what to avoid? | Don't write long recipes | A recipe has 10 steps at most |
  | Does a person have to check it? | Sort the imports: a tool does it | The name of a cook never appears in a recipe |

**Expected output:** 8 rules, and each one fits in one or two sentences.

### Stage 3: From 40 to 12

- [ ] Read the 40 rules of `AGENTS.md`. In `REPORT.md`, write the number of each rule that you remove next to its reason:

  | Reason | What it means |
  | ------ | ------------- |
  | Repeated | Another rule already says it |
  | Vague | Two people would understand different things |
  | Personal | It's the taste of one person, not a need of the project |
  | Contradictory | It says the opposite of another one |
  | False | It talks about something that doesn't exist in the project |
  | A tool does it | `ruff` finds it better than a person |
  | Everybody knows it | The agent doesn't need you to tell it |

- [ ] There are two pairs of rules that contradict each other. Vera has already found one: find the other. Solve both with the code, not with your taste, and write which file proves you right
- [ ] Write the new `AGENTS.md`: what the project is in two sentences, how to run it and test it, and **12 rules at most**, with yours and the ones that survived

**Expected output:** an `AGENTS.md` that you can read in one minute.

### Stage 4: Met or not met

`change.diff` is a change that an agent prepared for Ruta Norte. The lines that start with `+` are new. It looks good, and its test passes.

- [ ] Give your `AGENTS.md` and `change.diff` to another person. Don't explain anything to them
- [ ] For each rule, that person writes `met`, `not met` or `doesn't apply`, and the line that proves it. Add their table to `REPORT.md`, with their name or their GitHub user if they agree
- [ ] If they doubt, or if you don't agree, **the problem is the rule**. Rewrite it, and write how it was before and how it is now

**Expected output:** at least two rules that `change.diff` doesn't meet, and no rule with the answer "it depends".

### Stage 5: The agent with your rules

- [ ] Open a **new** chat, so the agent reads the new file, and ask it: `Add a function that counts the bikes that are in repair, and show the number in main.py`
- [ ] Before you accept it, read the change with `git diff` and go through your 12 rules. Write in `REPORT.md` which ones it met and which ones it didn't
- [ ] If it didn't meet one, improve the rule and try again **once**. Then go back to the original code with `git restore "*.py"`

**Expected output:** your report shows what your rules achieved, and also what they didn't. A rule helps the agent, but it doesn't force it.

⚠️ **IMPORTANT:** The agent can propose and write. You decide, read each change, check it and answer for it.

> Note: In class you will probably finish stages 1 and 2. The review of stage 4 needs another person: agree on a time with a classmate.
>
> Note: This project uses few calls. Start a new chat in each stage: in a long chat, the agent sends the whole conversation again with each message, and it costs more.

---

## ✅ What We Will Evaluate

- [ ] `REPORT.md` has at least 4 good practices and 4 bad ones, and all of them exist in the file that it says
- [ ] The 8 rules are about this project, and each one can be answered with `met` or `not met` in front of a change
- [ ] `AGENTS.md` has 12 rules at most, and none is repeated, vague, personal or contradictory
- [ ] The two contradictions are solved with a file of the project as proof
- [ ] Another person applied the rules to `change.diff`, and the doubts ended in a better rule
- [ ] The Python code is the same as at the beginning

> Note: Your rules don't have to be the same as the ones of another person. They have to be true, and it must be possible to check them.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that `AGENTS.md` and `REPORT.md` are there.
2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.
3. **Submit it on 4Geeks.com.** On this project's page, click the **paper plane** button in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
