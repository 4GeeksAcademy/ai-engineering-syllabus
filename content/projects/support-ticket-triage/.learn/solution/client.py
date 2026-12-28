"""The only module that talks to the language model."""

from dataclasses import dataclass

from openai import OpenAI

from config import Settings

TIMEOUT_SECONDS = 30
TEMPERATURE = 0


@dataclass
class Answer:
    """What the model wrote, and the tokens that it used."""

    text: str
    input_tokens: int
    output_tokens: int


def create_client(settings: Settings) -> OpenAI:
    """Create the client, without automatic retries."""
    return OpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
        timeout=TIMEOUT_SECONDS,
        max_retries=0,
    )


def ask(client: OpenAI, model: str, system: str, user: str) -> Answer:
    """Send one system message and one user message."""
    response = client.chat.completions.create(
        model=model,
        temperature=TEMPERATURE,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    text = response.choices[0].message.content or ""
    if response.usage is None:
        return Answer(text, 0, 0)
    return Answer(text, response.usage.prompt_tokens, response.usage.completion_tokens)
