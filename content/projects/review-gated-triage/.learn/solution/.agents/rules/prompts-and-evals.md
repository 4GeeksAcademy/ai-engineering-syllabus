# Prompts and evaluations

1. **A prompt is a file of `prompts/`.** Its text is never in Python.
   Comes from: `prompt_files.py`. Check: there are no instructions for the model inside a `.py` file.
2. **A version that has already been evaluated doesn't change.** To try something, copy it with the next number: `triage_v3.md`.
   Comes from: `prompts/triage_v1.md` and `prompts/triage_v2.md`, with their scores in `evals/`. Check: the change adds a file and doesn't touch the old ones.
3. **Each new version changes one single thing**, and `evals/REPORT.md` says which one.
   Comes from: `evals/REPORT.md`, "The change". Check: compare the two files.
4. **No text of the golden set is in a prompt.**
   Comes from: `tests/test_golden_set.py`. Check: that test passes.
