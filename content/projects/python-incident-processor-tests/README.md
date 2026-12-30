# Test Suite for the Incident Processor in Python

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

> 📌 This project continues **Harden the Incident Processor**. You will work in the same repository, in a new branch.

Last week, a developer at Kelvia changed one character in the incident processor: a `<=` became a `<`. The program continued to work, without errors. But since that day, every ticket with a score of 1 was rejected as invalid.

The angriest customers disappeared from the report, and the average went up. Raquel, who leads the support team, celebrated it in the monthly meeting. Nobody noticed until a store called to ask why nobody had answered its complaints.

> "I can't check every number by hand each time that somebody touches the program.
>
> I want something that tells us **in a few seconds** if it still does what it should: the validation, the damaged files, the alerts, the agent directory, and of course the emails.
>
> And don't tell me that the tests pass. **Show me that they fail** when the program is wrong."

### What Raquel will see

When everything is right:

```text
.......................................                                  [100%]
39 passed in 0.55s
```

When somebody makes the same change again:

```text
.................................F.....                                  [100%]
=========================== short test summary info ============================
FAILED tests/test_validator.py::test_the_limits_of_the_score_are_valid[1] - AssertionError: assert ['invalid_score'] == []
1 failed, 38 passed in 0.44s
```

The number of tests and the names will be yours. What matters is the second session: a suite that never fails doesn't protect anybody.

---

## 🌱 How to Start the Project

1. Open **your** copy of the incident processor repository, on your computer or in Codespaces. If you didn't finish the previous project, create a repository from the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy) and copy the files of its [reference solution](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening/.learn/solution) and the ones in [`starter`](https://github.com/4GeeksAcademy/ai-engineering-syllabus/tree/main/content/projects/python-incident-processor-hardening/starter).

2. Update `main` and create the branch for this project. If the previous Pull Request is still open, merge it into `main` first:

   ```bash
   git switch main
   git pull
   git switch -c test/incident-processor
   ```

3. Install the testing tools. `--dev` means that you need them to develop, but not to run the program:

   ```bash
   uv add httpx pyyaml
   uv add --dev pytest pytest-asyncio
   ```

4. Add this at the end of `pyproject.toml`. This way, the tests can import your modules from the `tests` folder:

   ```toml
   [tool.pytest.ini_options]
   pythonpath = ["."]
   asyncio_default_fixture_loop_scope = "function"
   ```

5. Create the folder `tests` with the file `test_validator.py`:

   ```python
   from validator import is_valid_agent_id


   def test_two_digits_are_valid():
       assert is_valid_agent_id("AGT-07")
   ```

   If your function has another name, change it here.

6. Run the tests. You already have the first one:

   ```bash
   uv run pytest -q
   ```

   ```text
   .                                                                        [100%]
   1 passed in 0.02s
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

| File | What it checks |
| ---- | -------------- |
| `tests/conftest.py` | Nothing: it has the fixtures that the other files share |
| `tests/test_validator.py` | Each reason to reject a record, and the limits |
| `tests/test_loader.py` | The damaged rows, and the files that can't be used |
| `tests/test_report.py` | The counts, the average and the alerts |
| `tests/test_fetcher.py` | The answers and the timeouts of the agent directory |
| `tests/test_privacy.py` | That no email appears anywhere |

Work in stages, and run the tests after each one. The names in this page are the ones of the reference solution: use yours.

### Stage 1: The validator

- [ ] In `conftest.py`, write a fixture `rules` with small rules and a fixture `row` with one valid row. Use only `@example.com` emails
- [ ] Test that the valid row has no problems
- [ ] With `@pytest.mark.parametrize`, test the **8 reasons**. Each case changes one field of the valid row and expects one reason
- [ ] Test the limits: a score of 1 and of 5 are valid, and 0 and 6 are not

**Expected output:** at least 13 tests pass.

### Stage 2: The files

- [ ] Write a fixture that creates a small CSV file in `tmp_path`, and returns its path
- [ ] Test the damaged rows with `parametrize`: columns that are missing, extra columns and a strange character. For this one, write the file with `encoding="latin-1"` and an `ñ`
- [ ] Test with `pytest.raises` that a file, a column or a rule that is missing raises your error. `match="status"` checks that the message has that word

**Expected output:** the new tests pass, and there are no new files in your repository.

### Stage 3: The report

- [ ] Test the average with 2 or 3 records, so you can calculate it by hand. Include one without a score
- [ ] Test the average when no record has a score
- [ ] Test the alerts exactly at the limit and just after it

**Expected output:** if you change `<` to `<=` in the alerts, one test fails. Then undo the change.

### Stage 4: The agent directory, without a network

- [ ] Simulate the directory with `httpx.MockTransport`. It receives a function that decides each answer, and no connection is opened:

  ```python
  def answer(request):
      if request.url.path.endswith("AGT-06"):
          raise httpx.ReadTimeout("Too slow", request=request)
      return httpx.Response(200, json={"agent_id": "AGT-01", "name": "Ana Ruiz", "team": "Returns"})


  def fake_client():
      return httpx.AsyncClient(base_url="http://test", transport=httpx.MockTransport(answer))
  ```

- [ ] Test a correct answer. An async test needs `@pytest.mark.asyncio` and `async def`
- [ ] Test that one agent with a timeout doesn't lose the others, and that the order doesn't change
- [ ] Test that the tickets of an agent without an answer go to `Unknown`

**Expected output:** the tests pass with `mock_api.py` turned off, and take less than 2 seconds.

### Stage 5: The emails

- [ ] Test the **whole program** with a small file that has a valid row, an invalid one, and a damaged one with an email in the first column. Look for `@` on the screen, in `output` and in `logs`

This fixture runs `main()` in a temporary folder, so the test doesn't touch your real files. `monkeypatch.setattr` replaces one name of a module during the test, and then restores it:

```python
@pytest.fixture
def run_program(tmp_path, monkeypatch):
    shutil.copytree(Path(main.__file__).parent / "config", tmp_path / "config")
    monkeypatch.setattr(main, "BASE", tmp_path)
    monkeypatch.setattr(main, "fetch_teams", lambda agent_ids, logger: {})

    def run(path):
        monkeypatch.setattr(sys, "argv", ["main.py", str(path)])
        return main.main()

    return run
```

- [ ] Read what the program showed on the screen with the `capsys` fixture: `capsys.readouterr().out`
- [ ] Check also that a file that doesn't exist ends with code `1`

**Expected output:** the complete suite passes.

### Stage 6: Prove it

- [ ] Commit your work. Then, in `validator.py`, make the change of the story: in the range of the score, change the first `<=` to `<`
- [ ] Run the tests and copy the failure. Then undo the change with `git restore validator.py`
- [ ] Invent **another bug** in a different module and repeat it. If no test fails, you have found a case that is missing: write it

**Expected output:** both bugs make at least one test fail, and without them all the tests pass.

⚠️ **IMPORTANT:** Don't change the program to make a test pass, unless the test has found a real bug. If that happens, fix it in its own commit and tell us in the Pull Request.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: A good name tells you what is broken without opening the test: `test_the_limits_of_the_score_are_valid` is better than `test_score_2`.
>
> Note: Write the expected value by hand. If the test calculates it with the same formula as the program, both can be wrong in the same way.
>
> Note: If a test needs `mock_api.py` or your real CSV file, it can fail for reasons that have nothing to do with the code.

---

## ✅ What We Will Evaluate

- [ ] All the tests pass with `uv run pytest`, with `mock_api.py` turned off
- [ ] The 8 reasons of the validator are covered with `parametrize`, and the limits of the score too
- [ ] The damaged rows and the files that can't be used have their own tests
- [ ] The HTTP answers are simulated, including a timeout
- [ ] One test runs the whole program and checks that there are no emails
- [ ] The tests only write in `tmp_path`
- [ ] The Pull Request shows that the suite fails with the bug of the story and with another one

---

## 📦 How to Submit

**What you submit:** the URL of your Pull Request.

1. **Push your branch** `test/incident-processor` and open a Pull Request to `main` in **your** repository. In the description, include:
   - The output of `uv run pytest -q` with all the tests passing
   - The failure with the bug of the story
   - The bug that you invented, and its failure
2. **Check that it is public.** Open the Pull Request URL in a private browser window. If you can see your changes, your reviewer can too.
3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
