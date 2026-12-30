"""One real call. Run it only when you want: uv run pytest -m live."""

import asyncio

import pytest

from client import create_client
from config import load_settings
from models import Ticket
from prompt_files import load_prompt
from triage import triage_batch


@pytest.mark.live
def test_real_model_returns_a_valid_triage():
    settings = load_settings()
    ticket = Ticket(id="KLV-X02", text="How do I download my last invoice?")
    results = asyncio.run(
        triage_batch(
            create_client(settings), settings, load_prompt("triage_v1"), [ticket]
        )
    )
    assert results[0].status == "valid"
