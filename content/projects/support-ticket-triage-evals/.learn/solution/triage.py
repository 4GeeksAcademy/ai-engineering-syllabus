"""Turn tickets into valid TicketTriage objects."""

import asyncio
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


async def triage_ticket(
    client: AsyncOpenAI, settings: Settings, prompt: Prompt, ticket: Ticket
) -> TriageResult:
    """Classify one ticket. If the answer isn't valid, tell the model why."""
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": prompt.text},
        {"role": "user", "content": ticket.text},
    ]
    retry_text = load_prompt("retry_v1").text
    total_cost = 0.0
    total_seconds = 0.0

    for attempt in range(1, MAX_ATTEMPTS + 1):
        log = {
            "ticket_id": ticket.id,
            "prompt_version": prompt.version,
            "model": settings.model,
            "attempt": attempt,
        }
        start = perf_counter()
        try:
            answer = await ask(client, settings.model, messages)
        except APITimeoutError:
            total_seconds += perf_counter() - start
            log_call(**log, result="timeout")
            continue
        seconds = perf_counter() - start
        price = cost(settings, answer)
        total_cost += price
        total_seconds += seconds
        log.update(
            input_tokens=answer.input_tokens,
            output_tokens=answer.output_tokens,
            cost=round(price, 6),
            seconds=round(seconds, 2),
        )
        try:
            triage = read_answer(answer.text)
        except ValidationError as error:
            log_call(**log, result="invalid")
            messages.append({"role": "assistant", "content": answer.text})
            messages.append(
                {"role": "user", "content": retry_text.replace("{error}", str(error))}
            )
            continue
        log_call(**log, result="valid")
        return TriageResult(
            ticket_id=ticket.id,
            status="valid",
            triage=triage,
            attempts=attempt,
            cost=total_cost,
            seconds=total_seconds,
        )

    return TriageResult(
        ticket_id=ticket.id,
        status="needs_review",
        attempts=MAX_ATTEMPTS,
        cost=total_cost,
        seconds=total_seconds,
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
