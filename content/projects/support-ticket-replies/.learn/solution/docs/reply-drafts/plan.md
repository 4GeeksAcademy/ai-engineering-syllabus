# Plan: reply drafts

## Parts

| File | What it does |
| ---- | ------------ |
| `prompts/reply_v1.md` | The instructions. The tone and the language are here |
| `models.py` | `ReplyDraft`, what the model answers, and `DraftResult`, what the program saves |
| `replies.py` | Prepares each call, validates the answer, puts the drafts in order and saves them |

`client.py`, `config.py` and `call_log.py` don't change: `replies.py` uses them.

## Signatures

```python
async def draft_reply(client, settings, prompt, ticket, result) -> DraftResult: ...
async def draft_batch(
    client, settings, prompt, tickets, results
) -> list[DraftResult]: ...
```

## Decisions

- **It reads `output/triage.json`** instead of classifying again. This way, the drafts use the triage that Raquel has already seen, and it isn't paid twice.
- **One call, without other attempts.** In the triage, a mistake is corrected. Here there's already a person who writes when the draft isn't valid.
- **`DraftResult` always says the reason** when there is no draft, so nobody has to look for it in the log.
- **3 calls at the same time**, as in the triage.
