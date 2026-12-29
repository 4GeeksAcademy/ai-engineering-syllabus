"""What a member has to pay."""


def calc(a, b, c):
    """Calculate."""
    return a * b + c * 150


def show_price(cents: int) -> str:
    """Write an amount for a person, for example 4.50 EUR."""
    return f"{cents // 100}.{cents % 100:02d} EUR"
