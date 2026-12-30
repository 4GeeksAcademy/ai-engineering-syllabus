"""Turn tickets into valid TicketTriage objects."""

import asyncio
from dataclasses import dataclass
from time import perf_counter

from openai import APITimeoutError, AsyncOpenAI
from openai.types.chat import ChatCompletionMessageParam
from pydantic import ValidationError

from call_log import log_call
from client import ask, cost
from config import Settings
from models import Ticket, TicketTriage, TriageResult
from prompt_files import Prompt, load_prompt

MAX_ATTEMPTS = 3
MAX_AT_THE_SAME_TIME = 3


def read_answer(text: str) -> TicketTriage:
    """Validate the JSON of an answer, even if there is text around it."""
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        text = text[start : end + 1]
    return TicketTriage.model_validate_json(text)


@dataclass
class Attempt:
    """What happened in one call to the model."""

    seconds: float
    cost: float = 0
    text: str = ""
    triage: TicketTriage | None = None
    error: str | None = None


async def try_once(
    client: AsyncOpenAI,
    settings: Settings,
    messages: list[ChatCompletionMessageParam],
    log: dict[str, object],
) -> Attempt:
    """Make one call, measure it and write one line in the log."""
    start = perf_counter()
    try:
        answer = await ask(client, settings.model, messages)
    except APITimeoutError:
        log_call(**log, result="timeout")
        return Attempt(seconds=perf_counter() - start)
    attempt = Attempt(
        seconds=perf_counter() - start, cost=cost(settings, answer), text=answer.text
    )
    try:
        attempt.triage = read_answer(answer.text)
    except ValidationError as error:
        attempt.error = str(error)
    log_call(
        **log,
        input_tokens=answer.input_tokens,
        output_tokens=answer.output_tokens,
        cost=round(attempt.cost, 6),
        seconds=round(attempt.seconds, 2),
        result="valid" if attempt.triage else "invalid",
    )
    return attempt


def correction(attempt: Attempt) -> list[ChatCompletionMessageParam]:
    """Return the messages that tell the model what was wrong in its answer."""
    if attempt.error is None:
        return []
    text = load_prompt("retry_v1").text.replace("{error}", attempt.error)
    return [
        {"role": "assistant", "content": attempt.text},
        {"role": "user", "content": text},
    ]


async def triage_ticket(
    client: AsyncOpenAI, settings: Settings, prompt: Prompt, ticket: Ticket
) -> TriageResult:
    """Classify one ticket. If the answer isn't valid, tell the model why."""
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": prompt.text},
        {"role": "user", "content": ticket.text},
    ]
    log: dict[str, object] = {
        "ticket_id": ticket.id,
        "prompt_version": prompt.version,
        "model": settings.model,
    }
    attempts: list[Attempt] = []
    while len(attempts) < MAX_ATTEMPTS:
        number = len(attempts) + 1
        attempt = await try_once(client, settings, messages, {**log, "attempt": number})
        attempts.append(attempt)
        if attempt.triage:
            break
        messages += correction(attempt)

    triage = attempts[-1].triage
    return TriageResult(
        ticket_id=ticket.id,
        status="valid" if triage else "needs_review",
        triage=triage,
        attempts=len(attempts),
        cost=sum(attempt.cost for attempt in attempts),
        seconds=sum(attempt.seconds for attempt in attempts),
    )


async def triage_batch(
    client: AsyncOpenAI, settings: Settings, prompt: Prompt, tickets: list[Ticket]
) -> list[TriageResult]:
    """Classify many tickets, with a limit of calls at the same time."""
    semaphore = asyncio.Semaphore(MAX_AT_THE_SAME_TIME)

    async def limited(ticket: Ticket) -> TriageResult:
        async with semaphore:
            return await triage_ticket(client, settings, prompt, ticket)

    # Let every ticket finish before raising an error, so no call is cut halfway
    results = await asyncio.gather(
        *[limited(ticket) for ticket in tickets], return_exceptions=True
    )
    finished: list[TriageResult] = []
    for result in results:
        if isinstance(result, BaseException):
            raise result
        finished.append(result)
    return finished
