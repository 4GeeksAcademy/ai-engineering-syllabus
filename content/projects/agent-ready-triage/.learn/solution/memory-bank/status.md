# Status

Last update: 2026-12-29

## What works

| What | Proof |
| ---- | ----- |
| Triage of the batch, with attempts and log | `uv run pytest`: 29 tests pass, 1 is not run (`live`) |
| Evaluation of 10 cases and comparison | `evals/REPORT.md`: `triage_v2` has 10/10 in priority, and `triage_v1` has 9/10 |
| Summary in streaming | `tests/test_summary.py` |

## Known problems

- `main.py` still uses `triage_v1`, although the report chose `triage_v2`. See `PROMPT_VERSION`.
- The case `KLV-G05`, with two topics, has the wrong category in both versions.
- The golden set has 10 cases. A difference of one can be chance.
- The scores of `evals/` come from a simulated model. They have to be repeated with a real one.
