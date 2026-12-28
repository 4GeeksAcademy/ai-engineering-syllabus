# Incident Report File Processor in Python - Reference Solution

Five modules that cover every requirement in the project README, using only functions, modules, collections and files:

- [`loader.py`](./loader.py): read the CSV and the YAML
- [`validator.py`](./validator.py): problems of each row and clean records
- [`report.py`](./report.py): counts, average and alerts
- [`writer.py`](./writer.py): save JSON
- [`main.py`](./main.py): the pipeline, in order
- [`config/rules.yaml`](./config/rules.yaml): lists, ranges and limits

To run it, copy these files to a project created from `python-hello`, add [`data/incidents-kelvia.csv`](../../data/incidents-kelvia.csv) in its `data` folder, and run:

```bash
uv add pyyaml
uv run main.py
```

## File contract

Other projects read these files. Don't change their names or fields.

| File | Content |
| ---- | ------- |
| `data/incidents-kelvia.csv` | Input, 100 records. It is never modified |
| `config/rules.yaml` | `valid_categories`, `valid_statuses`, `min_description_length`, `score_range`, `alerts` |
| `output/summary.json` | `total_records`, `valid_records`, `invalid_records`, `invalid_by_reason`, `by_category`, `by_status`, `average_score`, `alerts` |
| `output/incidents_clean.json` | List of 96 records: `ticket_id`, `date`, `client_company`, `category`, `description`, `agent_id`, `status`, `satisfaction_score` (number or `null`) |

## Expected results

| Value | Reference |
| ----- | --------- |
| Records | 100 in total, 96 valid, 4 invalid |
| Invalid | `KLV-000012` agent, `KLV-000043` category, `KLV-000071` email, `KLV-000088` score |
| By status | OPEN 29, CLOSED 53, DISCARDED 14 |
| By category | DELIVERY 31, RETURN 23, BILLING 17, TECHNICAL 14, COMPLAINT 11 |
| Average score | 3.45 |
| Alerts | Both |

## Key decisions

- **`clean_record` builds a new dictionary with the fields to keep.** Removing the email from the original row is easier to forget.
- **`invalid` only keeps the ID and the problems**, so no email can reach the screen.
- **The counts start at 0 for every value.** The summary always has the same fields, even in a month without complaints.
- **A record with two problems counts in both reasons.** The reasons can add up to more than `invalid_records`.
- **Text is checked with `isdigit()` before `int()`**, because `try/except` is outside the scope of this project.
- **If no record has a score, the average is `null`** and there is no alert for it.
- **Paths start at `Path(__file__).parent`**, so the program works from any folder.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| The average is not 3.45 | Empty scores counted as 0, or invalid records included |
| More than 4 invalid records | An empty score is rejected in tickets that are not `CLOSED` |
| `ValueError` in `int()` | An empty score was converted |
| `FileNotFoundError` from another folder | Paths written as `"data/..."` |
| `"satisfaction_score": "5"` | The score was not converted |
| The limits are in the code | Part of the YAML was ignored |

## Reviewing a different solution

Accept other function names and other ways to divide the validation. The two output files and the reference values are fixed.
