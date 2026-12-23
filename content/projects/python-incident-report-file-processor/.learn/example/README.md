# Library Loans: From Files to Files (Class Example)

> **For instructors:** Short live demo (about 30 minutes) for `python-incident-report-file-processor`. It uses the same ideas in a different story: read a CSV, take the limits from a YAML file, convert types and write a JSON summary. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A library wants a weekly summary of its loans: how many books were returned, the average number of days, and a warning if there are too many late loans.

### Scope note

This is smaller than the student project, on purpose:

- 6 rows instead of 100, so the result can be checked by hand.
- One output file instead of two.
- Two validation rules instead of eight.

---

## What to build

`loans.csv`:

```csv
loan_id,reader_email,days
L-1,ana@example.com,5
L-2,luis@example.com,21
L-3,,8
L-4,eva@example.com,
L-5,tom@example.com,abc
L-6,sara@example.com,16
```

`limits.yaml`:

```yaml
max_days: 15
max_late_loans: 1
```

- [ ] Read both files with paths relative to the script
- [ ] Reject the rows without an email and the rows whose days are not digits. An empty value means that the book hasn't been returned: it is valid, and it becomes `None`
- [ ] Calculate the average with the returned books only
- [ ] Write `summary.json`, without emails

Suggested pace: 8 minutes for reading, 12 for validating, 10 for the summary and questions.

---

## Verify together

```json
{
  "total": 6,
  "valid": 4,
  "invalid": 2,
  "average_days": 14.0,
  "late_loans": 2,
  "alert": true
}
```

- [ ] The invalid rows are `L-3` and `L-5`
- [ ] The average is (5 + 21 + 16) / 3. `L-4` doesn't count as 0
- [ ] With `max_late_loans: 2` the alert becomes `false` without changing the code

---

## Discussion questions

1. What would happen to the average if an empty value became 0?
2. Why are the limits in a YAML file and not in the code?
3. Which data in this file should never appear in a public repository?
