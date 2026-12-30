# Sorted ID Lookup Tool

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

At Kelvia, the support team receives calls like this one: "I'm calling about ticket KLV-000042". The person who answers scrolls through the list until they find it. With 96 tickets it's slow. The company expects to reach **100,000**.

Raquel, who leads the team, asks you for two things:

> "First, a tool where I type the ID and see the ticket. If it doesn't exist, tell me.
>
> Second, I need to choose how it will search when we have 100,000 tickets. One developer says that going through the list is enough because computers are fast. Another one wants to keep the list sorted, and a third one wants a dictionary. I don't want opinions. **Show me the times** and tell me in one line which one you choose and why."

You will write the three strategies, measure them with 1,000 and 100,000 IDs, and defend your choice with a table.

### What Raquel will see

```text
=== Ticket Lookup ===
Records loaded: 96

Ticket ID (or exit): klv-000042
KLV-000042 | 2026-10-22 | Mar Books | COMPLAINT | CLOSED
Customer unhappy with the tone of the reply

Ticket ID (or exit): KLV-000043
KLV-000043 not found.

Ticket ID (or exit): exit

=== Benchmark: 100 searches, times in milliseconds ===

  Items  Sort list  Build dict     Linear   Binary     Dict     Found
   1000      0.287       0.155      2.817    0.119    0.016  50/50/50
 100000     55.986      39.826    859.855    0.255    0.031  50/50/50
```

**Your times will be different**, because they depend on the computer. What matters is the comparison between them.

- **Sort list** and **Build dict** are the cost of getting ready: they are paid once, before the first search.
- **Linear**, **Binary** and **Dict** are the time of the same 100 searches: 50 IDs that exist and 50 that don't.
- **Found** shows how many IDs each strategy found. The three numbers must be the same.

Raquel decides tomorrow. Bring her a table, not an opinion.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Create a folder called `data` with the file `incidents_clean.json`. You have two options:
   - If you finished the **Incident Report File Processor**, copy the file from its `output` folder.
   - If you didn't, download it with this command. If it doesn't work on your computer, open the link in your browser and save the file:

     In Git Bash, macOS, Linux or Codespaces:

     ```bash
     curl -o data/incidents_clean.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/sorted-id-lookup-tool/data/incidents_clean.json
     ```

     In PowerShell:

     ```powershell
     curl.exe -o data/incidents_clean.json https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/sorted-id-lookup-tool/data/incidents_clean.json
     ```

4. Create `make_ids.py`. It creates the IDs for the benchmark, and you don't need to change it:

   ```python
   import random


   def make_ids(amount):
       """Return a list of ticket IDs in random order. The seed makes it repeatable."""
       ids = [f"KLV-{number:06d}" for number in range(1, amount + 1)]
       random.seed(6)
       random.shuffle(ids)
       return ids
   ```

5. Create `loader.py`:

   ```python
   import json


   def load_records(path):
       with open(path, encoding="utf-8") as file:
           return json.load(file)
   ```

6. Open `main.py` and replace its content with this code:

   ```python
   from pathlib import Path

   from loader import load_records

   BASE = Path(__file__).parent

   records = load_records(BASE / "data" / "incidents_clean.json")

   print("=== Ticket Lookup ===")
   print(f"Records loaded: {len(records)}")
   ```

7. Run it from the terminal, in the project folder. It already works: it loads the file and counts the records.

   ```bash
   uv run main.py
   ```

   ```text
   === Ticket Lookup ===
   Records loaded: 96
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `loader.py` | Read the JSON file and return the records sorted by ID |
| `search.py` | The three search strategies |
| `make_ids.py` | Create the IDs for the benchmark. It is already written |
| `benchmark.py` | Measure and show the table |
| `main.py` | Ask for the IDs and show the tickets, and then the table |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: Find a ticket

- [ ] Sort the records by `ticket_id` when you load them, and create a list with only the IDs in the same order
- [ ] In `search.py`, write a **binary search** by hand. It returns the position of the ID, or `-1` if it isn't there
- [ ] Ask for IDs until the user types `exit`. Lowercase letters work too: `"klv-000042".upper()` gives you `"KLV-000042"`

The IDs are text, but they can be sorted without converting them. They all have 6 digits, with zeros on the left, so the alphabetical order is the same as the numerical order.

**Expected output:**

```text
=== Ticket Lookup ===
Records loaded: 96

Ticket ID (or exit): klv-000042
KLV-000042 | 2026-10-22 | Mar Books | COMPLAINT | CLOSED
Customer unhappy with the tone of the reply

Ticket ID (or exit): KLV-000043
KLV-000043 not found.

Ticket ID (or exit): exit
```

### Stage 2: The other two strategies

- [ ] Write a **linear search**: go through the list from the beginning until you find the ID
- [ ] Write a function that creates a dictionary from the list, with the ID as key and its position as value, and another one that **searches in the dictionary**
- [ ] The three searches return the same: the position, or `-1`

**Expected output** when you try them with the list `["KLV-000001", "KLV-000005", "KLV-000009"]`:

| ID | Linear | Binary | Dictionary |
| -- | -----: | -----: | ---------: |
| `KLV-000001` | 0 | 0 | 0 |
| `KLV-000009` | 2 | 2 | 2 |
| `KLV-000004` | -1 | -1 | -1 |

### Stage 3: Measure

- [ ] In `benchmark.py`, create 1,000 and 100,000 IDs with `make_ids`
- [ ] Prepare the 100 IDs to search: the first 50 of the list, and 50 that don't exist, from `KLV-900000` to `KLV-900049`
- [ ] Measure separately, with `time.perf_counter`, how long it takes to sort the list and to build the dictionary
- [ ] Measure the same 100 searches with each strategy and count how many IDs it finds
- [ ] Show the table

The binary search needs the sorted list. The linear search and the dictionary use the list as it comes.

**Expected output:** a table like the one in the challenge, with `50/50/50` in the last column of both rows.

### Stage 4: The conclusion

- [ ] Run the program 3 times and check that the comparison doesn't change, even if the numbers do
- [ ] Write the `README.md` of your repository with your table and **a one-line conclusion**: which strategy you recommend for 100,000 tickets, and which number of the table supports it

These questions can help you:

- What happens to each time when there are 100 times more IDs?
- If you only had to search **once**, would it be worth sorting the list or building the dictionary?

### Check your work

- [ ] Search for the first ID, the last one, one that doesn't exist and an empty text
- [ ] Search for `KLV-000043`. It isn't in the file, because its record was not valid

⚠️ **IMPORTANT:** Use only what you have learned so far: functions, modules, collections, files, sorting, linear and binary search, and `time.perf_counter`. Classes are outside the scope of this project.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: `make_ids` returns the IDs in random order on purpose. Sorting a list that is already sorted is much faster, and the table would be misleading.
>
> Note: Times below 1 millisecond change a lot from one run to the next, because the computer is doing other things. Don't base your conclusion on a small difference between them.
>
> Note: One function can receive another one, as you saw with `key=`. This way, one function can measure the three strategies.

---

## ✅ What We Will Evaluate

- [ ] The program runs with `uv run main.py` and finds a ticket by its ID
- [ ] An ID that doesn't exist shows `not found`, and the program continues
- [ ] The binary search is written by hand and works with the first ID, the last one and one that doesn't exist
- [ ] The three strategies find the same IDs
- [ ] The time to get ready is measured separately from the time to search
- [ ] The README has the results table with 1,000 and 100,000 IDs
- [ ] The conclusion is one line long and is supported by the table

> Note: The exact times are not evaluated, because they change on each computer.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that your Python files, `data/incidents_clean.json` and the `README.md` with your table and conclusion are there.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add sorted ID lookup tool"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
