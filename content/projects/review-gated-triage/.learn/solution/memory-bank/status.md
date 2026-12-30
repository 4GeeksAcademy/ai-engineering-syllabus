# Status

Last update: 2026-12-30

## What works

| What | Proof |
| ---- | ----- |
| Triage of the batch, with attempts and log | `uv run pytest`: 83 tests pass, 1 is not run (`live`) |
| Evaluation of 11 cases and comparison | `evals/REPORT.md`: `triage_v2` has 11/11 in priority, and `triage_v1` has 9/11 |
| Reply drafts, without sending them | `tests/acceptance/test_reply_drafts.py`: 13 of those tests |
| A draft that promises a refund goes to a person | `tests/acceptance/test_refund_promises.py` and `tests/test_refunds.py` |
| The attempts, the cost and the log of the triage don't change by accident | `tests/fixed/test_triage_calls.py`: 11 tests |
| Skills `write-spec` and `add-golden-case`, and the command `/check` | `docs/toolkit/activation.md` |
| Summary in streaming | `tests/test_summary.py` |

## Known problems

- `refunds.py` looks for words. A promise written in another way can pass, so a person has to read every draft.
- `main.py` still uses `triage_v1`, although the report chose `triage_v2`. See `PROMPT_VERSION`. `KLV-G11` is a real ticket that failed because of this.
- The case `KLV-G05`, with two topics, has the wrong category in both versions.
- The golden set has 11 cases. A difference of one can be chance.
- `compare.py` doesn't notice that two versions were evaluated with a different number of cases: it can say `11/10`.
- The scores of `evals/` come from a simulated model. They have to be repeated with a real one.
