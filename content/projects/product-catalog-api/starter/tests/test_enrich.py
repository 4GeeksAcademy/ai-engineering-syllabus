"""Acceptance tests of the suggestions. If one is wrong, a person changes it.

They replace `ask_model` of `llm.py`, so they don't spend any call.
"""

import importlib
import json
from types import SimpleNamespace

import httpx2
import pytest
from openai import APIStatusError, APITimeoutError

LAMP = {
    "name": "Lamp mod. 44",
    "supplier_text": "TABLE LAMP metal base,, black",
    "supplier_cost": 11.4,
    "price": 29.9,
}
GOOD = {
    "description": "A black table lamp with a metal base. The bulb isn't included.",
    "category": "lighting",
    "tags": ["lamp", "black", "metal"],
}
REQUEST = httpx2.Request("POST", "http://localhost")


@pytest.fixture
def model(api, monkeypatch):
    """Replace the model. `answers` is what it says, and `calls` what it receives."""
    llm = importlib.import_module("llm")
    fake = SimpleNamespace(answers=[json.dumps(GOOD)], calls=[])

    async def fake_ask_model(name: str, supplier_text: str) -> str:
        fake.calls.append((name, supplier_text))
        answer = fake.answers[min(len(fake.calls), len(fake.answers)) - 1]
        if isinstance(answer, Exception):
            raise answer
        return answer

    monkeypatch.setattr(llm, "ask_model", fake_ask_model)
    return fake


@pytest.fixture
def lamp(api):
    """Create a product and return the path of its suggestions."""
    return f"/products/{api.post('/products', json=LAMP).json()['id']}"


def test_a_suggestion_answers_201_with_its_own_id(api, model, lamp):
    response = api.post(f"{lamp}/enrich")
    assert response.status_code == 201
    suggestion = response.json()
    assert set(suggestion) == {"id", "product_id", "description", "category", "tags"}
    assert f"/products/{suggestion['product_id']}" == lamp
    assert {key: suggestion[key] for key in GOOD} == GOOD


def test_the_model_receives_the_name_and_the_text_with_one_call(api, model, lamp):
    api.post(f"{lamp}/enrich")
    assert model.calls == [(LAMP["name"], LAMP["supplier_text"])]


def test_the_suggestion_is_saved_and_the_product_does_not_change(api, model, lamp):
    suggestion = api.post(f"{lamp}/enrich").json()
    product = api.get(lamp).json()
    assert product["suggestions"] == [suggestion]
    assert product["name"] == LAMP["name"]
    assert product["supplier_text"] == LAMP["supplier_text"]


def test_a_second_suggestion_does_not_replace_the_first_one(api, model, lamp):
    ids = [api.post(f"{lamp}/enrich").json()["id"] for _ in range(2)]
    saved = [suggestion["id"] for suggestion in api.get(lamp).json()["suggestions"]]
    assert saved == ids and ids[0] != ids[1]


def test_each_product_only_has_its_suggestions(api, model, lamp):
    other = f"/products/{api.post('/products', json=LAMP).json()['id']}"
    first = api.post(f"{lamp}/enrich").json()
    second = api.post(f"{other}/enrich").json()
    assert first["id"] != second["id"]
    assert api.get(other).json()["suggestions"] == [second]


def test_a_product_that_does_not_exist_answers_404_without_a_call(api, model):
    assert api.post("/products/99/enrich").status_code == 404
    assert model.calls == []


@pytest.mark.parametrize(
    "answer",
    [
        "Sorry, I can't help with that",
        "",
        json.dumps(GOOD | {"category": "bestsellers"}),
        json.dumps(GOOD | {"tags": []}),
        json.dumps(GOOD | {"description": ""}),
        json.dumps({"description": GOOD["description"]}),
        APITimeoutError(request=REQUEST),
        APIStatusError(
            "no budget", response=httpx2.Response(429, request=REQUEST), body=None
        ),
    ],
    ids=[
        "a text",
        "nothing",
        "a new category",
        "no tags",
        "no description",
        "missing fields",
        "timeout",
        "no budget",
    ],
)
def test_if_the_model_fails_it_answers_502_and_saves_nothing(api, model, lamp, answer):
    model.answers = [answer]
    response = api.post(f"{lamp}/enrich")
    assert response.status_code == 502
    assert isinstance(response.json()["detail"], str)
    assert api.get(lamp).json()["suggestions"] == []


def test_after_a_failure_it_works_again(api, model, lamp):
    model.answers = ["not valid", json.dumps(GOOD)]
    assert api.post(f"{lamp}/enrich").status_code == 502
    assert api.post(f"{lamp}/enrich").status_code == 201
