"""The only module that talks to the language model."""

from dataclasses import dataclass

from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessageParam

from config import Settings

TIMEOUT_SECONDS = 30
TEMPERATURE = 0


@dataclass
class Answer:
    """What the model wrote, and the tokens that it used."""

    text: str
    input_tokens: int
    output_tokens: int


def create_client(settings: Settings) -> AsyncOpenAI:
    """Create the client, without automatic retries."""
    return AsyncOpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout=TIMEOUT_SECONDS,
        max_retries=0,
    )


async def ask(
    client: AsyncOpenAI, model: str, messages: list[ChatCompletionMessageParam]
) -> Answer:
    """Send a conversation and return the answer."""
    response = await client.chat.completions.create(
        model=model, temperature=TEMPERATURE, messages=messages
    )
    text = response.choices[0].message.content or ""
    if response.usage is None:
        return Answer(text, 0, 0)
    return Answer(text, response.usage.prompt_tokens, response.usage.completion_tokens)


def cost(settings: Settings, answer: Answer) -> float:
    """Calculate the cost of one answer, in dollars."""
    return (
        answer.input_tokens * settings.price_input
        + answer.output_tokens * settings.price_output
    ) / 1_000_000
