# Clean Up Your Python Code - Review Guide

There is no single solution: each student cleans their own code. This guide helps you review it.

## Reference: the same rules in our solutions

| Project | Warnings at the beginning | Detail |
| ------- | ------------------------- | ------ |
| [Incident Report File Processor](../../../python-incident-report-file-processor/.learn/solution) | 14 | 13 functions without a docstring and 1 long line |
| [Digital Wallet Domain Model](../../../python-digital-wallet-domain-model/.learn/solution) | 26 | 16 docstrings and 10 long lines |

Pyright shows 0 errors in both from the beginning. In the incident processor this doesn't mean much, because without type hints there is almost nothing to check. This is why stage 4 asks for them.

You can see the incident processor with docstrings and type hints in the solution of the [next project of the series](../../../python-incident-processor-hardening/.learn/solution): `validator.py`, `report.py` and `writer.py` keep the same logic.

## How to review it

1. Clone the branch and run `uv sync`, `uv run ruff check` and `uv run pyright`.
2. Check that `pyproject.toml` has the rules of the README, and that no other rule is ignored.
3. Search for `noqa` and `type: ignore`.
4. Run the program. The incident processor must still show 100 records, 96 valid and an average of 3.45.
5. Read the commits. Open two at random: does each one do what its message says?
6. Read five docstrings without looking at the code. Do you know what each function returns?

## Common mistakes

| What you see | What to say |
| ------------ | ----------- |
| `"""Load rows."""` in `load_rows` | Ask what the function returns, and what happens in the special cases |
| A single commit with everything | Ask how they would undo only the change of names |
| `Any` or `object` in every type hint | Pyright passes, but it checks nothing |
| A rule was added to `ignore` | Ask them to fix the code or to explain it in the Pull Request |
| The output changed | A name was changed in one place only, or the logic was touched |
| The JSON has other keys | They changed the keys of a dictionary, thinking that they were variables |
