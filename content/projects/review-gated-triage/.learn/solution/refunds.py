"""Find promises of refunds in a text. In doubt, it says yes: a person decides."""

import re

# English and Spanish. "Devolución" alone isn't here: it can be a parcel
REFUND = re.compile(
    r"refund|reimburs|(return|give back) your money"
    r"|\bmoney\b.*\b(back|returned)\b"
    r"|\bcredit\w*\b.*\b(amount|card|account)\b|\babonar"
    r"|reembols|(devol|devuel)\w*.*\b(dinero|importe)"
    r"|\b(dinero|importe)\b.*\b(devol|devuel)",
    re.IGNORECASE,
)
CHECKS_IF = re.compile(
    r"\b(check|see|ask|review)\b.*?\b(if|whether)\b"
    r"|\b(comprob|revis|consult|pregunt|ver)\w*\b.*?\bsi\b",
    re.IGNORECASE,
)
SAYS_NO = re.compile(
    r"\b(can't|cannot|can not|not able to)\b|\bno (podemos|podremos|es posible)\b",
    re.IGNORECASE,
)
CUSTOMER_ASKED = re.compile(
    r"\byou (asked|ask|requested|want|wanted)\b"
    r"|\b(has|habías) (pedido|solicitado)\b"
    r"|\b(pediste|pides|quieres|solicitas|solicitaste)\b",
    re.IGNORECASE,
)
# "We'll check it and refund you" has two parts, and the second one is a promise
PARTS = re.compile(
    r"[.!?;\n]+|,? (?:but|pero) "
    r"|,? (?:and|y) (?=we\b|refund|reimburs|return|te\b|le\b|reembols|devol)",
    re.IGNORECASE,
)
DONE_OR_COMING = re.compile(
    r"\b(will|have processed|have issued|has been|is on its way)\b|'ll\b|'ve\b"
    r"|\bhemos\b|\bharemos\b|\b(reembolsar|devolver|abonar)(emos|án)\b|\brecibirás\b",
    re.IGNORECASE,
)


def promises_refund(text: str) -> bool:
    """Return True if a part of the text says that the customer receives money."""
    parts = PARTS.split(text.replace("’", "'"))
    return any(_is_promise(part) for part in parts if REFUND.search(part))


def _is_promise(part: str) -> bool:
    """Decide on a part that mentions a refund."""
    check = CHECKS_IF.search(part)
    # "Refund you if..." isn't a check: the refund has to be after the "if"
    if check and not REFUND.search(part[: check.end()]):
        return False
    if SAYS_NO.search(part):
        return False
    return DONE_OR_COMING.search(part) is not None or not CUSTOMER_ASKED.search(part)
