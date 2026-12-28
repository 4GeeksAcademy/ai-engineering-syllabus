# Harden the Incident Processor in Python - Reference Solution

It starts from the reference solution of `python-incident-report-file-processor`:

- [`loader.py`](./loader.py): checks the files, and separates the damaged rows
- [`teams.py`](./teams.py): new. Team of each agent and open tickets per team
- [`main.py`](./main.py): `main()`, the messages, the log and the exit code
- [`validator.py`](./validator.py), [`report.py`](./report.py) and [`writer.py`](./writer.py): the same logic, with type hints and docstrings
- [`config/rules.yaml`](./config/rules.yaml): it doesn't change

The files in [`starter`](../../starter) are given to the students: `mock_api.py`, `models.py`, `fetcher.py` and `log_setup.py`.

To run it, copy these files and the ones in `starter` to a project created from `python-hello`, add both CSV files to `data`, and start the directory in another terminal with `uv run mock_api.py`:

```bash
uv add httpx pyyaml
uv run main.py
uv run main.py data/incidents-kelvia-dirty.csv
```

## Expected results

| Value | Clean file | Damaged file |
| ----- | ---------- | ------------ |
| Records read | 100 | 101 |
| Skipped | 0 | 6 |
| Valid / invalid | 96 / 4 | 91 / 4 |
| Average score | 3.45 | 3.46 |
| Alerts | Both | Only the average |
| Agents without an answer | `AGT-06`, `AGT-18` | `AGT-06`, `AGT-18` |

| Line | Damage |
| ---- | ------ |
| 6 | It ends after the fourth column |
| 20 | A comma in the description |
| 35 | A comma at the end. The original program accepted this row |
| 53 | A character in another encoding |
| 78 and 79 | A line break split one ticket. In line 79, **the first column is an email** |

## Key decisions

- **A damaged row is skipped, and a damaged file stops the program.** With a column missing, all the results would be wrong.
- **`InputError` is one type for all the problems with the files.** `main()` only has to catch one. A `ValueError` with a clear message is also correct.
- **`errors="replace"`** loses only the row with the strange character. Without it, Python stops reading the file.
- **The ID is shown only if it looks like one**, because of line 79.
- **`raise ... from error`** keeps the original error for the technical team.
- **The results are saved before asking the directory**, so a slow service can't leave Raquel without files.
- **`summary.json` doesn't include the skipped rows**, because its fields are fixed.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| An email in the log | The complete row, or the ID of line 79, was logged |
| 5 skipped rows, not 6 | Line 35 was accepted: the extra column is empty |
| 4 skipped rows and many reasons per record | Damaged rows reach the validator |
| `KeyError` with a file without a column | The header is not checked |
| The log has no extra fields | The data is inside the message |
| Exit code 0 after an error | `sys.exit` is missing |

## Reviewing a different solution

Accept other names, other ways to divide the modules and other messages. The two output files, the 6 skipped rows and the absence of emails are fixed. In the Pull Request, a good answer to "what did you decide not to catch" is any error that would reveal a bug in the code, such as a `TypeError`.
