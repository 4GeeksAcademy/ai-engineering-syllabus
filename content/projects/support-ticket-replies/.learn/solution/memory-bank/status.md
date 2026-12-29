# Status

Last update: 2026-12-29

## What works

| What | Proof |
| ---- | ----- |
| Triage of the batch, with attempts and log | `uv run pytest`: 42 tests pass, 1 is not run (`live`) |
| Evaluation of 10 cases and comparison | `evals/REPORT.md`: `triage_v2` has 10/10 in priority, and `triage_v1` has 9/10 |
| Reply drafts, without sending them | `tests/acceptance/test_reply_drafts.py`: 13 of those tests |
| Summary in streaming | `tests/test_summary.py` |

## Known problems

- A draft can promise a refund: only the prompt forbids it. It happened in the first run, `KLV-B06`. See T7 in `docs/reply-drafts/tasks.md`.
- `main.py` still uses `triage_v1`, although the report chose `triage_v2`. See `PROMPT_VERSION`.
- The case `KLV-G05`, with two topics, has the wrong category in both versions.
- The golden set has 10 cases. A difference of one can be chance.
- The scores of `evals/` come from a simulated model. They have to be repeated with a real one.
