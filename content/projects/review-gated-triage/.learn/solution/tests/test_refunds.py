"""Cases of refund promises that came up in the review of the Pull Request."""

import pytest

from refunds import promises_refund


@pytest.mark.parametrize(
    "text",
    [
        "We can't send another mug, but we'll refund you.",
        "You’ll receive a refund",
        "If you send us a photo, we will refund it",
        "No podemos cambiarla, pero te devolveremos el importe.",
        "Full refund for you!",
        "We'll check if it was charged twice and refund you.",
        "Revisaremos el pago y te devolveremos el dinero si hay un error.",
        "Your money will be returned.",
        "We'll credit the amount to your card.",
        "Te abonaremos los 20 euros.",
    ],
)
def test_promises_that_are_easy_to_miss(text):
    assert promises_refund(text)


@pytest.mark.parametrize(
    "text",
    [
        "You can return the parcel in any shop.",
        "Tu devolución ha llegado al almacén.",
        "",
    ],
)
def test_texts_that_do_not_talk_about_money(text):
    assert not promises_refund(text)
