# Concurrent Agent Fetcher in Python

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

Kelvia answers support tickets for online stores. Its 20 agents are divided into teams, such as Returns or Billing, and the list of who works in each team is in an internal service: the **agent directory**.

Raquel, who leads the support team, needs that list for a report. Her current program asks the directory about one agent, waits for the answer, and then asks about the next one. It takes too long, and some answers never seem to arrive.

> "I need the **name and the team** of the 20 agents. The directory answers slowly, but it can take several questions at the same time, so don't make me wait for them one by one.
>
> Don't ask for all of them at once either: other people use that service. **Five at a time, at most.**
>
> If an agent takes **more than 2 seconds**, move on and tell me which one is missing. I prefer 17 answers now to a program that stops.
>
> And show me how much time we save. If it isn't a lot, I'll keep the old program."

### What Raquel will see

```text
=== Agent Directory ===
AGT-01 | Ana Ruiz | Returns
AGT-02 | Ben Okafor | Billing
AGT-03 | Carla Mendes | Technical
AGT-04 | David Kim | Deliveries
AGT-05 | Elena Popova | Returns
AGT-06 | no answer after 2 s
AGT-07 | Greta Lind | Technical
AGT-08 | Hugo Torres | Deliveries
AGT-09 | Irene Costa | Returns
AGT-10 | Jonas Weber | Billing
AGT-11 | Karima Said | Technical
AGT-12 | Leo Martin | Deliveries
AGT-13 | no answer after 2 s
AGT-14 | Nico Ferrari | Billing
AGT-15 | Olga Novak | Technical
AGT-16 | Pablo Vidal | Deliveries
AGT-17 | Quinn Murphy | Returns
AGT-18 | no answer after 2 s
AGT-19 | Samir Aziz | Technical
AGT-20 | Tessa Bakker | Deliveries

Answered: 17 of 20
No answer: AGT-06, AGT-13, AGT-18

One by one: 12.1 s
Up to 5 at the same time: 3.4 s
3.6 times faster
```

**Your times will be slightly different.** What matters is the comparison between them. The three agents without an answer are always the same.

Raquel decides today which program she keeps. Show her the difference.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Install **httpx**, the library that makes the requests:

   ```bash
   uv add httpx
   ```

4. Download the agent directory. It is a small server that runs on your computer, so you don't need an account or a key. If the command doesn't work, open the link in your browser and save the file:

   In Git Bash, macOS, Linux or Codespaces:

   ```bash
   curl -o mock_api.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-concurrent-agent-fetcher/mock_api.py
   ```

   In PowerShell:

   ```powershell
   curl.exe -o mock_api.py https://raw.githubusercontent.com/4GeeksAcademy/ai-engineering-syllabus/main/content/projects/python-concurrent-agent-fetcher/mock_api.py
   ```

5. Start the directory and **leave that terminal open**:

   ```bash
   uv run mock_api.py
   ```

   ```text
   Agent directory ready at http://127.0.0.1:8000/agents/AGT-01
   Press Ctrl+C to stop it
   ```

6. Open `main.py` and replace its content with this code:

   ```python
   import asyncio

   import httpx

   API_URL = "http://127.0.0.1:8000"


   async def main():
       print("=== Agent Directory ===")
       async with httpx.AsyncClient(base_url=API_URL) as client:
           response = await client.get("/agents/AGT-01")
           print(response.json())


   asyncio.run(main())
   ```

7. Open a **second terminal** and run your program. It already works: it asks about one agent.

   ```bash
   uv run main.py
   ```

   ```text
   === Agent Directory ===
   {'agent_id': 'AGT-01', 'name': 'Ana Ruiz', 'team': 'Returns'}
   ```

### What this code does

| Code | What it means |
| ---- | ------------- |
| `httpx.AsyncClient(base_url=API_URL)` | The object that makes the requests. All of them start with the same address |
| `async with ... as client:` | Like the `with` you use to open files: it closes the client at the end |
| `await client.get("/agents/AGT-01")` | Asks for one agent and waits. Meanwhile, Python can do other tasks |
| `response.json()` | Turns the answer into a dictionary |

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | Its job |
| ---- | ------- |
| `mock_api.py` | The agent directory. It is already written: don't change it |
| `models.py` | The `FetchResult` dataclass |
| `fetcher.py` | Ask the directory: one agent, all of them one by one, and all of them at the same time |
| `main.py` | Measure the two ways and show the report |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: One agent, one result

- [ ] In `models.py`, create the dataclass `FetchResult` with these fields:

  | Field | Type | Content |
  | ----- | ---- | ------- |
  | `agent_id` | `str` | The ID you asked for |
  | `name` | `str \| None` | The name, or `None` if there was no answer |
  | `team` | `str \| None` | The team, or `None` if there was no answer |
  | `seconds` | `float` | How long that request took |
  | `timed_out` | `bool` | `True` if there was no answer in time |

- [ ] In `fetcher.py`, write `fetch_agent(client, agent_id)`. It asks for one agent and returns a `FetchResult`
- [ ] Measure the seconds with `time.perf_counter`

**Expected output** when you print the result for `AGT-01`. Your seconds will be different:

```text
FetchResult(agent_id='AGT-01', name='Ana Ruiz', team='Returns', seconds=0.31, timed_out=False)
```

### Stage 2: The 20 agents, one by one

- [ ] Create the list of IDs, from `AGT-01` to `AGT-20`
- [ ] Write `fetch_one_by_one(client, agent_ids)`. It returns a list of `FetchResult`, in the same order
- [ ] Measure the total time

**Expected output:** 20 results, in about 18 seconds. Three agents take 4 seconds each: `AGT-06`, `AGT-13` and `AGT-18`.

### Stage 3: Stop waiting after 2 seconds

- [ ] Add the timeout to `fetch_agent`

When the time runs out, httpx raises an error called `httpx.TimeoutException`. This is the structure that catches it, so the program can continue. Put your code in it:

```python
    try:
        response = await client.get(f"/agents/{agent_id}", timeout=2)
    except httpx.TimeoutException:
        # Python comes here when 2 seconds go by without an answer.
        # Return a FetchResult without name or team, and with timed_out=True.
        ...
    # Python comes here when there was an answer.
```

**Expected output:** the program ends in about 12 seconds. 17 agents have a name and a team, and 3 have `timed_out=True`.

### Stage 4: Up to five at the same time

- [ ] Write `fetch_all(client, agent_ids, limit=5)` with `asyncio.gather` and an `asyncio.Semaphore`
- [ ] It returns the results in the same order as the IDs

**Expected output:** the same 20 results, in 3 or 4 seconds.

### Stage 5: The report

- [ ] Show each agent with their name and team, or `no answer after 2 s`
- [ ] Show how many answered, and which ones didn't
- [ ] Show both times and how many times faster the second one is

**Expected output:** the complete session shown in the challenge.

### Check your work

- [ ] Change the limit from 5 to 1: both ways take almost the same. Then set it back to 5
- [ ] Run the program 3 times: the agents without an answer don't change

⚠️ **IMPORTANT:** Use only what you have learned so far: functions, modules, collections, type hints, dataclasses and `asyncio`. This page explains the rest.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: If **none** of the 20 agents answers, or you see `ConnectError`, the directory is not running. Go back to step 5 of the start.
>
> Note: If the time doesn't improve in stage 4, look for an `await` inside a loop. It waits for each answer before it asks for the next one.
>
> Note: `asyncio.gather` returns the results in the order in which you gave it the tasks, not in the order in which they finish.

---

## ✅ What We Will Evaluate

- [ ] The program runs with `uv run main.py` while the directory is running, and `httpx` is in `pyproject.toml`
- [ ] The report has the 20 agents in order: 17 with name and team, and 3 without an answer
- [ ] A timeout doesn't stop the program or lose the other answers
- [ ] There are never more than 5 requests at the same time
- [ ] The concurrent version is at least 2 times faster than the one that goes one by one
- [ ] `fetch_agent` and `fetch_all` return `FetchResult` objects, with type hints

> Note: The exact seconds are not evaluated, because they change on each computer.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that your four Python files, `pyproject.toml` and `uv.lock` are there.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add concurrent agent fetcher"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
