"""The streaming, with a fake stream."""

import asyncio

import pytest

from summary import show_stream


async def fake_stream(*pieces):
    for piece in pieces:
        await asyncio.sleep(0.05)
        yield piece


@pytest.mark.asyncio
async def test_shows_and_returns_the_complete_text(capsys):
    text, first, total = await show_stream(fake_stream("Two", " tickets", " today."))
    assert text == "Two tickets today."
    assert capsys.readouterr().out == "Two tickets today.\n"
    assert first is not None and first < total


@pytest.mark.asyncio
async def test_empty_stream():
    text, first, _ = await show_stream(fake_stream())
    assert (text, first) == ("", None)
