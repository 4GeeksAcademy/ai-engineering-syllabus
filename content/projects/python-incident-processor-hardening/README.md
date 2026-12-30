# Harden the Incident Processor in Python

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

> 📌 This project continues your **Incident Report File Processor**. You will work in the same repository, in a new branch.

Your incident processor worked well for a month. Today Raquel, who leads the support team at Kelvia, ran it with a new file and it stopped with twenty lines of red text. There was no summary, and nobody knew what was wrong.

The file was damaged. The store that sent it had opened it in another program, and some rows were broken: columns that are missing, commas that shouldn't be there, a strange character. Out of a hundred tickets, only five were damaged, but the program lost them all.

> "A few bad rows can't leave me without a report. **Skip them, tell me which ones they are, and continue.**
>
> But if the file isn't there, or a whole column is missing, don't invent anything: **stop and tell me why** in one sentence that I can understand.
>
> I also want a **log**, so the technical team can find out what happened without asking me.
>
> And one more thing: I'd like to see the **open tickets of each team**. The agent directory knows the team of each agent. If it doesn't answer, I still want my report.
>
> Remember the rule about the **emails**: they can't appear on the screen, in the results or in the log. Not even when the row is broken."

### What Raquel will see

With the damaged file:

```text
=== Incident Report Processor ===
Records read: 101
Skipped: 6
- line 6, KLV-000005: missing_columns
- line 20, KLV-000019: too_many_columns
- line 35, KLV-000034: too_many_columns
- line 53, KLV-000052: invalid_encoding
- line 78, KLV-000077: missing_columns
- line 79, no ID: missing_columns
Valid: 91
Invalid: 4
- KLV-000012: invalid_agent_id
- KLV-000043: invalid_category
- KLV-000071: invalid_email
- KLV-000088: missing_score

Alerts: 1
- Average score 3.46 is below the minimum of 4.0

Open tickets by team:
- Billing: 4
- Deliveries: 6
- Returns: 2
- Technical: 9
- Unknown: 4

Files saved in output: summary.json, incidents_clean.json
Details in logs/processor.log
```

And this is part of `logs/processor.log`, with one JSON object per line:

```json
{"time": "2026-12-28T16:33:28", "level": "WARNING", "message": "row_skipped", "line": 6, "ticket_id": "KLV-000005", "reason": "missing_columns"}
{"time": "2026-12-28T16:33:28", "level": "WARNING", "message": "row_skipped", "line": 79, "ticket_id": null, "reason": "missing_columns"}
{"time": "2026-12-28T16:33:30", "level": "WARNING", "message": "agent_timeout", "agent_id": "AGT-06", "seconds": 2.0}
```

With a file that doesn't exist:

```text
=== Incident Report Processor ===
Error: File not found: november.csv
```

A program that fails is normal. A program that fails without explaining anything is what costs a morning.

---

## 🌱 How to Start the Project

1. Open **your** copy of the Incident Report File Processor repository, on your computer or in Codespaces. If you didn't finish that project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of its [reference solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-report-file-processor/.learn/solution) and its [CSV file](https://github.com/4GeeksAcademy/ai-engineering-syllabus/blob/main/content/projects/python-incident-report-file-processor/data/incidents-kelvia.csv).

2. Update `main` and create the branch for this project. If you cleaned that code in another branch, merge it into `main` first:

   ```bash
   git switch main
   git pull
   git switch -c feature/harden-processor
   ```

3. Install the libraries:

   ```bash
   uv add httpx pyyaml
   ```

4. Download the damaged file and the four modules that are already written. If a command doesn't work, open the [project folder](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening) and download the files from there:

   In Git Bash, macOS, Linux or Codespaces:

   ```bash
   curl -o data/incidents-kelvia-dirty.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/data/incidents-kelvia-dirty.csv
   curl -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/starter/{mock_api,models,fetcher,log_setup}.py"
   ```

   In PowerShell:

   ```powershell
   curl.exe -o data/incidents-kelvia-dirty.csv https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/data/incidents-kelvia-dirty.csv
   curl.exe -O "https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-incident-processor-hardening/starter/{mock_api,models,fetcher,log_setup}.py"
   ```

   | File | What it does |
   | ---- | ------------ |
   | `mock_api.py` | The agent directory: a small server that runs on your computer |
   | `models.py` and `fetcher.py` | Ask the directory for many agents at the same time. If you did the **Concurrent Agent Fetcher**, you can use yours |
   | `log_setup.py` | Turns each log message into a line of JSON |

5. Add this line to `.gitignore`. The logs belong to each computer, not to the repository:

   ```text
   logs/
   ```

6. Keep a copy of your current results. You will need it at the end:

   ```bash
   uv run main.py
   cp -r output output-before
   ```

   The program shows the same report as in the previous project. It begins like this:

   ```text
   === Incident Report Processor ===
   Records read: 100
   Valid: 96
   Invalid: 4
   ```

   The second command doesn't show anything: it creates the folder `output-before`.

7. In `main.py`, change `incidents-kelvia.csv` to `incidents-kelvia-dirty.csv` and run the program. It stops with an error, and its last line looks like this:

   ```text
   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf1 in position 6615: invalid continuation byte
   ```

   That is your starting point. Undo the change.

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

First decide what kind of problem each one is. That decides what the program does:

| Problem | What the program does | Log level |
| ------- | --------------------- | --------- |
| A row is damaged | Skips it and continues | `WARNING` |
| An agent doesn't answer in time | Shows the tickets of that agent in the team `Unknown` | `WARNING` |
| The directory is not running | Shows all the tickets in the team `Unknown` | `ERROR` |
| The CSV or the YAML file doesn't exist | Explains it in one line and stops | `ERROR` |
| The CSV has no records, or a column is missing | Explains it in one line and stops | `ERROR` |
| A rule is missing in the YAML file | Explains it in one line and stops | `ERROR` |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: A `main()` function and any file

- [ ] Move the code of `main.py` to a function called `main()`, and call it inside `if __name__ == "__main__":`. This way, another file can import your module without running it
- [ ] Let Raquel choose the file. `sys.argv` is the list of words of the command: `sys.argv[1]` is the first one after `main.py`. Without it, use the file of always

**Expected output:** `uv run main.py` shows the same as before. `uv run main.py data/incidents-kelvia-dirty.csv` still fails.

### Stage 2: Stop with an explanation

- [ ] In `loader.py`, check that the file exists, that it has all the columns and that the YAML file has all the rules. If not, `raise` an error with a clear message
- [ ] In `main()`, catch that error, show `Error:` with the message, and stop
- [ ] End with exit code 1, so other programs know that it failed: `main()` returns `1`, and the last line is `sys.exit(main())`. When everything goes well, it returns `0`

**Expected output** of `uv run main.py data/november.csv`:

```text
=== Incident Report Processor ===
Error: File not found: november.csv
```

### Stage 3: Skip the damaged rows

- [ ] In `loader.py`, separate the complete rows from the damaged ones. For each damaged row, keep only its line, its ID and the reason:

  | Reason | How to recognize it |
  | ------ | ------------------- |
  | `too_many_columns` | `csv.DictReader` keeps the extra values in the key `None` |
  | `missing_columns` | `csv.DictReader` fills the columns that are missing with the value `None` |
  | `invalid_encoding` | Open the file with `errors="replace"`: each byte that can't be read becomes the character `"\ufffd"` |

- [ ] Show how many rows you skipped, and which ones. `Records read` includes them

**Expected output:** the numbers of the challenge: 101 read, 6 skipped, 91 valid and 4 invalid. There were 100 tickets, but a line break split one of them into two rows.

### Stage 4: The log

- [ ] Create the logger at the beginning of `main()`: `logger = setup_logging(BASE / "logs" / "processor.log")`
- [ ] Log the start and the end of the run with `INFO`, each skipped row with `WARNING`, and the errors that stop the program with `ERROR`
- [ ] Put the data in `extra`, not in the message. This way, a program can search by reason:

  ```python
  logger.warning("row_skipped", extra={"line": 6, "ticket_id": "KLV-000005", "reason": "missing_columns"})
  ```

**Expected output:** `logs/processor.log` has one line for each of the 6 skipped rows, and there is no `@` in the file.

### Stage 5: The open tickets of each team

- [ ] Start the directory in a second terminal and leave it open: `uv run mock_api.py`. When it's ready, it shows `Agent directory ready at` and an address
- [ ] Write a module `teams.py`. It asks for the agents who have open tickets, and returns the team of each one. This is how you use the fetcher:

  ```python
  async def ask_directory(agent_ids):
      async with httpx.AsyncClient(base_url="http://127.0.0.1:8000") as client:
          return await fetch_all(client, agent_ids)
  ```

- [ ] Log each agent with `timed_out=True`. Their tickets go to the team `Unknown`
- [ ] If the directory is not running, httpx raises `httpx.ConnectError`. Log it and continue
- [ ] Show the open tickets of each team, in alphabetical order

**Expected output:** the complete session shown in the challenge.

### Check your work

- [ ] **The results of always don't change.** Run `uv run main.py` and compare `output` with `output-before`. If this command shows nothing, they are identical. Then delete `output-before`:

  ```bash
  git diff --no-index output-before output
  ```

- [ ] Stop the directory with `Ctrl+C` and run the program again: the report ends, with all the tickets in `Unknown`
- [ ] Search for `@` in `output` and `logs`. There must be no results
- [ ] Delete one rule from `rules.yaml`: the program tells you which one is missing. Then put it back

⚠️ **IMPORTANT:** Catch only the errors that you expect, by name. `except:` and `except Exception:` also hide your own mistakes, and the program would seem to work.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: In a damaged row, **any column can contain anything**, even the ID. Look at line 79 of the file. Show and log the ID only if it looks like an ID.
>
> Note: The skipped rows are not in `summary.json`. Its fields are fixed because other projects read it, and `total_records` is still valid plus invalid.
>
> Note: `reader.line_num` tells you which line of the file `csv.DictReader` is reading.
>
> Note: On Windows, if the directory is not running, you may see one timeout for each agent instead of `ConnectError`. Both are correct.

---

## ✅ What We Will Evaluate

- [ ] With the file of always, `summary.json` and `incidents_clean.json` are identical to the previous ones
- [ ] With the damaged file, the program ends and shows 6 skipped rows with their line and reason
- [ ] A missing file, column or rule ends in a one-line message and exit code 1, without a traceback
- [ ] The log is JSON, with one line per skipped row and the correct levels
- [ ] There are no emails on the screen, in `output` or in the log
- [ ] The report ends even if some agents don't answer or the directory is not running
- [ ] There is no `except:` or `except Exception:`

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `feature/harden-processor` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The complete output with the damaged file
   - Three lines of your log: one row, one agent and one error that stops the program
   - One sentence: which problem did you decide **not** to catch, and why?
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

> When your work is reviewed, merge the Pull Request into `main`. The next project of this series starts there.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
