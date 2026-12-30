"""Acceptance tests of the products. If one is wrong, a person changes it."""

import re

import pytest

LAMP = {
    "name": "Lamp mod. 44",
    "supplier_text": "TABLE LAMP metal base,, black",
    "supplier_cost": 11.4,
    "price": 29.9,
}
PUBLIC = {"id", "name", "supplier_text", "price"}


def test_a_new_product_answers_201_with_its_id(api):
    response = api.post("/products", json=LAMP)
    assert response.status_code == 201
    assert response.json()["name"] == "Lamp mod. 44"
    assert isinstance(response.json()["id"], int)


def test_each_product_has_a_different_id(api):
    first = api.post("/products", json=LAMP).json()["id"]
    second = api.post("/products", json=LAMP).json()["id"]
    assert first != second


@pytest.mark.parametrize(
    "change",
    [
        {"name": ""},
        {"supplier_text": ""},
        {"supplier_text": "a" * 2001},
        {"supplier_cost": -1},
        {"price": 0},
        {"price": "cheap"},
    ],
)
def test_data_that_is_not_valid_answers_422_and_saves_nothing(api, change):
    assert api.post("/products", json=LAMP | change).status_code == 422
    assert api.get("/products").json() == []


def test_the_list_has_all_the_products(api):
    for name in ("Lamp", "Vase"):
        api.post("/products", json=LAMP | {"name": name})
    response = api.get("/products")
    assert response.status_code == 200
    assert [product["name"] for product in response.json()] == ["Lamp", "Vase"]


def test_one_product_has_its_suggestions(api):
    number = api.post("/products", json=LAMP).json()["id"]
    response = api.get(f"/products/{number}")
    assert response.status_code == 200
    assert set(response.json()) == PUBLIC | {"suggestions"}
    assert response.json()["suggestions"] == []


def test_a_product_that_does_not_exist_answers_404(api):
    assert api.get("/products/99").status_code == 404


def test_the_cost_of_the_supplier_never_comes_out(api):
    created = api.post("/products", json=LAMP)
    number = created.json()["id"]
    assert set(created.json()) == PUBLIC
    assert set(api.get("/products").json()[0]) == PUBLIC
    assert "supplier_cost" not in api.get(f"/products/{number}").json()


def test_the_documentation_does_not_show_the_cost(api):
    documentation = api.get("/openapi.json").json()
    for path, method, code in (
        ("/products", "post", "201"),
        ("/products", "get", "200"),
        ("/products/{product_id}", "get", "200"),
    ):
        answer = documentation["paths"][path][method]["responses"][code]
        models = re.findall(r"#/components/schemas/(\w+)", str(answer))
        assert models, f"{method} {path} doesn't say which model comes out"
        for model in models:
            fields = documentation["components"]["schemas"][model]["properties"]
            assert "supplier_cost" not in fields, f"{method} {path} shows the cost"
