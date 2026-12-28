# Incident Report File Processor in Python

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

Nexova answers support tickets for other companies. Every month, its ticket system exports a file with all the incidents. Raquel, who leads the support team, opens it in a spreadsheet, deletes the rows with errors, counts by hand and writes a summary. It takes her a whole morning, and last month she deleted a row that was right.

She asked you for a program that does it the same way every time:

> "I give you the CSV file and you give me a **summary**. How many records are right, how many are wrong and why, how many there are of each category and status, and the average satisfaction score.
>
> I also want **alerts**. If the average is below 4.0 or there are more than 25 open tickets, I need to know. But those limits change, and I don't know how to program: let me change them in a **configuration file**.
>
> Save the **clean records** too, in another file. Other teams will use them, so the numbers must be numbers.
>
> One thing is not negotiable: the file has our customers' **emails**. Check that they are there, but they can't appear in any result, on the screen or in the files. And never change the original file."

### What Raquel will see

```text
=== Incident Report Processor ===
Records read: 100
Valid: 96
Invalid: 4
- NXV-000017: missing_client_company
- NXV-000043: invalid_category
- NXV-000086: invalid_email
- NXV-000090: missing_score

Alerts: 2
- Average score 3.84 is below the minimum of 4.0
- 27 open tickets, over the maximum of 25

Files saved in output: summary.json, incidents_clean.json
```

The program also creates two files. The names, the fields and their order are fixed, because other projects will read them.

**`output/summary.json`**

```json
{
  "total_records": 100,
  "valid_records": 96,
  "invalid_records": 4,
  "invalid_by_reason": {
    "missing_client_company": 1,
    "invalid_category": 1,
    "invalid_description": 0,
    "invalid_agent_id": 0,
    "invalid_status": 0,
    "invalid_email": 1,
    "missing_score": 1,
    "invalid_score": 0
  },
  "by_category": {
    "TECHNICAL": 28,
    "BILLING": 18,
    "ACCESS": 21,
    "HR_QUERY": 17,
    "COMPLAINT": 12
  },
  "by_status": {
    "OPEN": 27,
    "CLOSED": 56,
    "DISCARDED": 13
  },
  "average_score": 3.84,
  "alerts": [
    "Average score 3.84 is below the minimum of 4.0",
    "27 open tickets, over the maximum of 25"
  ]
}
```

**`output/incidents_clean.json`**: a list with the 96 valid records. These are two of them:

```json
[
  {
    "ticket_id": "NXV-000001",
    "date": "2024-01-18",
    "client_company": "FinServ Group",
    "category": "ACCESS",
    "description": "Role permissions not updated after department change",
    "agent_id": "AGT-08",
    "status": "CLOSED",
    "satisfaction_score": 5
  },
  {
    "ticket_id": "NXV-000006",
    "date": "2024-01-07",
    "client_company": "UrbanMobility SA",
    "category": "ACCESS",
    "description": "Client admin cannot create sub-accounts",
    "agent_id": "AGT-12",
    "status": "OPEN",
    "satisfaction_score": null
  }
]
```

Raquel has the next monthly meeting on Friday. This time she wants to bring the numbers without losing a morning.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **GitHub Codespaces (recommended):** click _Code → Codespaces → Create codespace on main_. Everything is already installed.
   - **On your computer:** [install uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor.

     ```bash
     git clone <your-repository-url>
     ```

3. Create three folders in your project: `data`, `config` and `output`. Then download the incident file to `data` with this command. If it doesn't work on your computer, open the link in your browser and save the file:

   ```bash
   curl -o data/incidents-nexova.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-report-file-processor/data/incidents-nexova.csv
   ```

4. Create `config/rules.yaml` with Raquel's rules:

   ```yaml
   valid_categories:
     - TECHNICAL
     - BILLING
     - ACCESS
     - HR_QUERY
     - COMPLAINT
   valid_statuses:
     - OPEN
     - CLOSED
     - DISCARDED
   min_description_length: 5
   score_range:
     min: 1
     max: 5
   alerts:
     min_average_score: 4.0
     max_open_tickets: 25
   ```

5. Create `loader.py`:

   ```python
   import csv


   def load_rows(path):
       with open(path, encoding="utf-8", newline="") as file:
           return list(csv.DictReader(file))
   ```

6. Open `main.py` and replace its content with this code:

   ```python
   from pathlib import Path

   from loader import load_rows

   BASE = Path(__file__).parent

   rows = load_rows(BASE / "data" / "incidents-nexova.csv")

   print("=== Incident Report Processor ===")
   print(f"Records read: {len(rows)}")
   ```

7. Run it from the terminal, in the project folder. It already works: it reads the file and counts the records.

   ```bash
   uv run main.py
   ```

   ```text
   === Incident Report Processor ===
   Records read: 100
   ```

> ⚠️ **About the emails:** the data in this file is fictional, so you can push it to your public repository. A real customer file must **never** be pushed to GitHub, not even for a moment.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Your program is a small pipeline: files come in, files go out, and each module has one job.

| File | Its job |
| ---- | ------- |
| `loader.py` | Read the CSV and the YAML |
| `validator.py` | Find the problems of each row and clean the valid ones |
| `report.py` | Count, calculate the average and find the alerts |
| `writer.py` | Save the JSON files |
| `main.py` | Call the other modules in order and show the result |

### The validation rules

A record is valid when it has no problems. A record can have more than one: count each of them.

| Reason | When it happens |
| ------ | --------------- |
| `missing_client_company` | The company is empty |
| `invalid_category` | The category is not in the list of the YAML file |
| `invalid_description` | The description is shorter than the minimum of the YAML file |
| `invalid_agent_id` | It isn't `AGT-` followed by two digits, such as `AGT-07` |
| `invalid_status` | The status is not in the list of the YAML file |
| `invalid_email` | There is no `@` |
| `missing_score` | The ticket is `CLOSED` and has no score |
| `invalid_score` | There is a score, but it isn't a whole number in the range of the YAML file |

An empty score in a ticket that is not `CLOSED` is correct.

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: Read the rules

- [ ] Install the library that reads YAML: `uv add pyyaml`. In the code it is imported as `yaml`
- [ ] Add a function to `loader.py` that reads `config/rules.yaml`
- [ ] Print the rules once to see how they arrive, and then delete that line

**Expected output** of `print(rules["alerts"])`:

```text
{'min_average_score': 4.0, 'max_open_tickets': 25}
```

### Stage 2: Find the wrong records

- [ ] In `validator.py`, write a function that receives a row and the rules, and returns a list with its problems. An empty list means that the record is valid
- [ ] Separate the valid rows from the invalid ones
- [ ] Show the ID and the problems of each invalid record

**Expected output:**

```text
=== Incident Report Processor ===
Records read: 100
Valid: 96
Invalid: 4
- NXV-000017: missing_client_company
- NXV-000043: invalid_category
- NXV-000086: invalid_email
- NXV-000090: missing_score
```

### Stage 3: Save the clean records

- [ ] Turn each valid row into a new dictionary, without `customer_email`
- [ ] Turn the score into a whole number. An empty score becomes `None`, which JSON writes as `null`
- [ ] In `writer.py`, write a function that saves the data in a JSON file

**Expected output:** `output/incidents_clean.json` has 96 records, and they look like the two examples above.

### Stage 4: The summary and the alerts

- [ ] Count the problems, the categories and the statuses. The summary shows all of them, even if they are 0
- [ ] Calculate the average score with 2 decimals, using only the valid records that have a score
- [ ] Compare the results with the limits of the YAML file and create the alerts
- [ ] Save `output/summary.json`

**Expected output:** the complete session and the summary shown in the challenge.

### Check your work

- [ ] Compare your `summary.json` with the one above, number by number
- [ ] Change `max_open_tickets` to `30` in the YAML file and run the program again: one alert disappears, and you didn't touch the code. Then set it back to `25`
- [ ] Search for `@` in the files of `output`. There must be no results
- [ ] Go to another folder with `cd output` and run `uv run ../main.py`. It must still find its files

⚠️ **IMPORTANT:** Use only what you have learned so far: variables, conditionals, loops, functions, modules, collections, and files with `pathlib`, `with open`, `csv`, `json` and `yaml`.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: Everything you read from a CSV is text, even the numbers. Before you use `int()`, check that the text only has digits: `"5".isdigit()` is `True`, and `"".isdigit()` and `"4.5".isdigit()` are `False`.
>
> Note: `"AGT-07".startswith("AGT-")` is `True`.
>
> Note: If a text has accents, `json.dump` writes them as codes. With `ensure_ascii=False` it writes them as they are.

---

## ✅ What We Will Evaluate

- [ ] The program runs with `uv run main.py`, and `pyyaml` is in `pyproject.toml`
- [ ] `output/summary.json` matches the reference: the same fields and the same numbers
- [ ] `output/incidents_clean.json` has 96 records, with the score as a number or `null`
- [ ] There are no emails in the output files or on the screen
- [ ] The original CSV file doesn't change
- [ ] Changing a limit in `rules.yaml` changes the alerts without touching the code
- [ ] The paths don't depend on the folder you run the program from
- [ ] Reading, validating, summarizing and writing are in separate modules

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that your five Python files, `pyproject.toml`, `uv.lock` and the `data`, `config` and `output` folders are there.

   ```bash
   git add .
   git commit -m "Add incident report processor"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **paper plane** button in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
