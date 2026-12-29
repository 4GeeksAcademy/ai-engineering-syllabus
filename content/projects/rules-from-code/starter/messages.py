"""The texts that the members receive."""

from models import Loan
from prices import show_price


def reminder(loan: Loan, late: int) -> str:
    """Write the reminder of a late loan."""
    return (
        f"Hello, {loan.member_name}. Your bike {loan.bike_id} is {late} days late. "
        f"The fee so far is {show_price(late * 150)}."
    )


def send_reminder(loan: Loan, late: int) -> None:
    """Send a reminder. For now, it only shows it on the screen."""
    print(f"SMS to {loan.member_name} ({loan.member_phone}): {reminder(loan, late)}")
