# Code

1. **Only `client.py` sends requests to the model.** The other modules use its functions, `ask` and `stream_text`.
   Comes from: `client.py`. Check: there is no `chat.completions` in another module.
2. **An answer of the model is never used without validation.** `read_answer` turns it into a `TicketTriage`.
   Comes from: `triage.py`, `read_answer`. Check: the text of an `Answer` doesn't arrive at the result without going through a Pydantic model.
3. **There are 3 calls at the same time at most**, and 3 attempts for each ticket. A new loop of calls uses `triage_batch`.
   Comes from: `triage.py`, `MAX_AT_THE_SAME_TIME` and `MAX_ATTEMPTS`. Check: there is no new `gather` without a `Semaphore`.
4. **The tests don't call the model.** The only one that does has the marker `live`.
   Comes from: `tests/test_live.py` and `pyproject.toml`. Check: a new test uses a prepared answer, or has `@pytest.mark.live`.
