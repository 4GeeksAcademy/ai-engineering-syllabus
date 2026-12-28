# Clean Up Your Python Code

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

Two of your programs work: the **Incident Report File Processor** and the **Digital Wallet Domain Model**. Next Monday, Bruno joins the team and will continue them. You won't be there to answer his questions.

Bruno has only asked for three things:

> "I can read code that I didn't write. What I can't do is guess.
>
> I want each function to tell me **what it does** before I read how it does it. I want the two projects to follow **the same rules**, so I don't have to get used to two styles. And I want the **history** to tell me what changed: if I see one commit called `fixes` with 400 lines, I won't even open it.
>
> And please, clean the code, but **don't change what it does**."

You will use two tools that professional teams run on every change:

| Tool | What it does |
| ---- | ------------ |
| **ruff** | Reads the code and tells you what doesn't follow the rules: unused imports, names, long lines, missing docstrings |
| **pyright** | Checks the types: for example, that you don't pass a text to a function that expects a number |

### What Bruno will see

In both projects:

```text
$ uv run ruff check
All checks passed!
$ uv run pyright
0 errors, 0 warnings, 0 informations
```

And a history that he can read:

```text
docs: add docstrings to the report module
docs: add docstrings to the validator module
refactor: add type hints to the loader module
style: split long lines
chore: add ruff and pyright
```

---

## 🌱 How to Start the Project

Do these steps in the **Incident Report File Processor** first. When you finish it, repeat them in the **Digital Wallet Domain Model**.

1. Open **your** repository, in Codespaces or on your computer.

2. Update `main` and create the branch for this project:

   ```bash
   git switch main
   git pull
   git switch -c chore/clean-code
   ```

3. Save what the program does now. You will need it to check that nothing has changed:

   ```bash
   uv run main.py > before.txt
   ```

4. Install the tools. `--dev` means that you need them to develop, but not to run the program:

   ```bash
   uv add --dev ruff pyright
   ```

5. Add this at the end of `pyproject.toml`:

   ```toml
   [tool.ruff.lint]
   select = ["E", "F", "I", "N", "D"]
   ignore = ["D100", "D104"]

   [tool.ruff.lint.pydocstyle]
   convention = "google"
   ```

   | Rules | What they check |
   | ----- | --------------- |
   | `E` | Style: spaces and lines of more than 88 characters |
   | `F` | Probable errors: names that don't exist, and imports and variables that nobody uses |
   | `I` | The order of the imports |
   | `N` | Names: `snake_case` for functions and `PascalCase` for classes |
   | `D` | Docstrings. `D100` and `D104` are ignored, so the modules don't need one |

6. Run both tools and write down how many warnings you have:

   ```bash
   uv run ruff check --statistics
   uv run pyright
   ```

   This is the result of one Incident Report File Processor. Yours will be different:

   ```text
   13	D103	undocumented-public-function
    1	E501	line-too-long
   Found 14 errors.
   ```

7. Make your first commit, only with the tools:

   ```bash
   git add pyproject.toml uv.lock
   git commit -m "chore: add ruff and pyright"
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

After each stage, run the program and make a commit. If something breaks, you will know exactly which change did it.

### Stage 1: What the tool can fix

- [ ] Run `uv run ruff check --fix`. It fixes the safe problems, such as the order of the imports
- [ ] Read what it changed with `git diff` before you make the commit

**Expected output:** fewer warnings than before, or the same if there was nothing safe to fix.

### Stage 2: What you have to fix

- [ ] Split the long lines so they are easier to read, not only shorter. Sometimes a variable with a good name is better than a line break
- [ ] Change the names that ruff points out, **in all the places where you use them**
- [ ] Delete what nobody uses

**Expected output:** only the `D` rules are left in `uv run ruff check --statistics`.

### Stage 3: Docstrings

- [ ] Write a docstring for each public class, method and function. If the name starts with `_`, it is private and doesn't need one

A useful docstring says what the name doesn't:

```python
# It repeats the name: Bruno learns nothing
def average_score(records):
    """Average score."""


# It answers what Bruno would ask
def average_score(records):
    """Return the average of the records that have a score, or None."""
```

- [ ] If you can't explain a function in one sentence, it probably does two things. Write it down for later: this project doesn't change the logic

**Expected output:** `uv run ruff check` shows `All checks passed!`

### Stage 4: Types that pyright can check

Pyright can only find a mistake if it knows what each function expects. The wallet already has type hints, but the incident processor probably doesn't.

- [ ] In the incident processor, add type hints to the parameters and to the return value of the public functions
- [ ] Run `uv run pyright` and fix what it finds. Use its normal configuration, not the `strict` mode

**Expected output:** `0 errors`. To see that it works, pass a text to a function that expects a list: pyright warns you without running the program. Then undo the change.

### Stage 5: The second project

- [ ] Repeat everything in the Digital Wallet Domain Model, with the same rules

### Check your work

- [ ] Check that both programs do the same as before. If this command shows nothing, there are no differences. Then delete the two text files:

  ```bash
  uv run main.py > after.txt
  git diff --no-index before.txt after.txt
  ```

- [ ] Read your history with `git log --oneline`. Can you tell what each commit does without opening it?

⚠️ **IMPORTANT:** Don't silence a warning with `# noqa` or `# type: ignore`. If you think that the tool is wrong, explain it in the Pull Request.

⚠️ **IMPORTANT:** Write the docstrings yourself. You can use AI to ask questions, such as what a rule means, but don't ask it to fix the code or to write the docstrings for you. You are the one who knows why each function exists.

> Note: The code of each rule is its best search term. `uv run ruff rule E501` explains it, with an example.
>
> Note: If you don't have one of the two projects, use another Python project of yours with at least two modules, and say it in the Pull Request.

---

## ✅ What We Will Evaluate

- [ ] `uv run ruff check` passes in both projects, with the rules of this page
- [ ] `uv run pyright` shows 0 errors in both projects
- [ ] The public functions of the incident processor have type hints
- [ ] The docstrings say something that the name doesn't
- [ ] There are no `# noqa` or `# type: ignore` without an explanation
- [ ] The programs do the same as before
- [ ] Each branch has at least 4 commits, with one type of change in each one

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request in the **Incident Report File Processor**.

1. **Push your branch** `chore/clean-code` in both repositories and open a Pull Request to `main` in each one. In the description of the incident processor, include:
   - The link to the Pull Request of the Digital Wallet Domain Model
   - How many warnings each project had at the beginning
   - The docstring that was the most difficult to write, and why
2. **Check that they are public.** Open both Pull Request URLs in a private browser window. If you can see your changes, your reviewer can too.
3. **Submit it on 4Geeks.com.** On this project's page, click the **paper plane** button in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge both Pull Requests into `main`. You will continue the incident processor in another project, and it starts there.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
