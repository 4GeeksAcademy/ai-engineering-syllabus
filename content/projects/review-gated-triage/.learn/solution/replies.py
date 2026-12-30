"""Write a draft of a reply for each ticket: uv run replies.py. It never sends it."""

import asyncio
import json
import sys
from pathlib import Path
from time import perf_counter

from openai import APIError, APITimeoutError, AsyncOpenAI
from openai.types.chat import ChatCompletionMessageParam
from pydantic import ValidationError

from call_log import log_call
from client import ask, cost, create_client
from config import Settings, load_settings
from models import DraftResult, ReplyDraft, Ticket, TriageResult
from prompt_files import Prompt, load_prompt
from refunds import promises_refund

BASE = Path(__file__).parent
TICKETS_PATH = BASE / "data" / "tickets_batch.json"
TRIAGE_PATH = BASE / "output" / "triage.json"
OUTPUT_PATH = BASE / "output" / "drafts.json"
PROMPT_VERSION = "reply_v1"
MAX_AT_THE_SAME_TIME = 3
ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2, None: 3}


def read_draft(text: str) -> ReplyDraft:
    """Validate the JSON of an answer, even if there is text around it."""
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        text = text[start : end + 1]
    return ReplyDraft.model_validate_json(text)


async def draft_reply(
    client: AsyncOpenAI,
    settings: Settings,
    prompt: Prompt,
    ticket: Ticket,
    result: TriageResult | None,
) -> DraftResult:
    """Write one draft with one call. If something fails, a person writes it."""
    if result is None or result.triage is None:
        return DraftResult(
            ticket_id=ticket.id,
            priority=None,
            status="needs_person",
            reason="The ticket has no valid triage",
        )
    priority = result.triage.priority
    content = {"ticket": ticket.text, "triage": result.triage.model_dump()}
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": prompt.text},
        {"role": "user", "content": json.dumps(content, ensure_ascii=False)},
    ]
    log = {
        "ticket_id": ticket.id,
        "prompt_version": prompt.version,
        "model": settings.model,
    }
    start = perf_counter()
    try:
        answer = await ask(client, settings.model, messages)
    except APITimeoutError:
        log_call(**log, result="timeout")
        return DraftResult(
            ticket_id=ticket.id,
            priority=priority,
            status="needs_person",
            reason="The model didn't answer in time",
            seconds=perf_counter() - start,
        )
    seconds = perf_counter() - start
    price = cost(settings, answer)
    draft = None
    reason = None
    outcome = "valid"
    try:
        draft = read_draft(answer.text)
    except ValidationError:
        reason = "The answer of the model wasn't valid"
        outcome = "invalid"
    if draft and promises_refund(draft.text):
        draft = None
        reason = "The draft promises a refund"
        outcome = "refund_promise"
    log_call(
        **log,
        input_tokens=answer.input_tokens,
        output_tokens=answer.output_tokens,
        cost=round(price, 6),
        seconds=round(seconds, 2),
        result=outcome,
    )
    return DraftResult(
        ticket_id=ticket.id,
        priority=priority,
        status="draft" if draft else "needs_person",
        draft=draft,
        reason=reason,
        cost=price,
        seconds=seconds,
    )


async def draft_batch(
    client: AsyncOpenAI,
    settings: Settings,
    prompt: Prompt,
    tickets: list[Ticket],
    results: list[TriageResult],
) -> list[DraftResult]:
    """Write all the drafts, with the most urgent tickets first."""
    semaphore = asyncio.Semaphore(MAX_AT_THE_SAME_TIME)
    by_id = {result.ticket_id: result for result in results}

    async def limited(ticket: Ticket) -> DraftResult:
        async with semaphore:
            result = by_id.get(ticket.id)
            return await draft_reply(client, settings, prompt, ticket, result)

    # Let every ticket finish before raising an error, so no call is cut halfway
    answers = await asyncio.gather(
        *[limited(ticket) for ticket in tickets], return_exceptions=True
    )
    drafts: list[DraftResult] = []
    for answer in answers:
        if isinstance(answer, BaseException):
            raise answer
        drafts.append(answer)
    return sorted(drafts, key=lambda draft: ORDER[draft.priority])


def show(drafts: list[DraftResult]) -> None:
    """Show each draft, what is missing and the totals."""
    for result in drafts:
        priority = result.priority or "NO PRIORITY"
        if result.draft is None:
            print(f"{result.ticket_id} | {priority} | needs a person: {result.reason}")
        else:
            print(f"{result.ticket_id} | {priority} | draft in {result.draft.language}")
            print(f"  {result.draft.text}".replace("\n", "\n  "))
            if result.draft.missing_info:
                print(f"  Missing: {', '.join(result.draft.missing_info)}")
        print()
    ready = sum(result.status == "draft" for result in drafts)
    print(f"Drafts to review: {ready} of {len(drafts)}")
    print(f"Total cost: ${sum(result.cost for result in drafts):.6f}")


def main() -> int:
    """Write the drafts of the last batch and save them."""
    print("=== Reply drafts. Nothing has been sent ===")
    try:
        settings = load_settings()
        rows = json.loads(TRIAGE_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("Error: output/triage.json doesn't exist. Run main.py first.")
        return 1
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    prompt = load_prompt(PROMPT_VERSION)
    print(f"Prompt: {prompt.version} | Model: {settings.model}\n")
    results = [TriageResult.model_validate(row) for row in rows]
    tickets = [
        Ticket.model_validate(row)
        for row in json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    ]
    client = create_client(settings)
    try:
        drafts = asyncio.run(draft_batch(client, settings, prompt, tickets, results))
    except APIError as error:
        print(f"Error: {type(error).__name__}. Nothing was saved.")
        return 1

    show(drafts)
    data = [draft.model_dump() for draft in drafts]
    OUTPUT_PATH.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print("\nSaved in output/drafts.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
