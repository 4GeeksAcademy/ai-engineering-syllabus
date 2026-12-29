"""The rules of a loan."""

from datetime import date, timedelta

from models import Bike, BikeStatus, Loan

LOAN_DAYS = 7


class LoanError(Exception):
    """A loan that can't be done, with the reason."""


def lend_bike(
    bike: Bike, loan_id: str, member_name: str, member_phone: str, today: date
) -> Loan:
    """Lend an available bike for a week."""
    if bike.status is not BikeStatus.AVAILABLE:
        raise LoanError(f"{bike.id} can't be lent: its status is {bike.status}")
    bike.status = BikeStatus.ON_LOAN
    return Loan(
        id=loan_id,
        bike_id=bike.id,
        member_name=member_name,
        member_phone=member_phone,
        start_date=today,
        due_date=today + timedelta(days=LOAN_DAYS),
    )


def days_late(loan: Loan, today: date) -> int:
    """Return how many days late a loan is, or 0 if it's on time."""
    if loan.returned:
        return 0
    return max((today - loan.due_date).days, 0)
