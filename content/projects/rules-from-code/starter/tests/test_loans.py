"""Tests of the loans. They create their own data and never read data/."""

from datetime import date

import pytest

from loans import LoanError, days_late, lend_bike
from models import Bike, BikeStatus, Loan

TODAY = date(2027, 5, 10)


def make_bike(status: BikeStatus) -> Bike:
    return Bike(id="RN-99", model="Test", status=status, day_price_cents=100)


def make_loan(due_date: date, returned: bool = False) -> Loan:
    return Loan("L-999", "RN-99", "Test", "555-0100", TODAY, due_date, returned)


def test_lending_an_available_bike_changes_its_status():
    bike = make_bike(BikeStatus.AVAILABLE)
    loan = lend_bike(bike, "L-999", "Test", "555-0100", TODAY)
    assert bike.status is BikeStatus.ON_LOAN
    assert loan.due_date == date(2027, 5, 17)


def test_a_bike_in_repair_cannot_be_lent():
    with pytest.raises(LoanError, match="RN-99"):
        lend_bike(make_bike(BikeStatus.IN_REPAIR), "L-999", "Test", "555-0100", TODAY)


def test_a_loan_is_late_after_its_due_date():
    assert days_late(make_loan(date(2027, 5, 7)), TODAY) == 3


def test_a_returned_loan_is_never_late():
    assert days_late(make_loan(date(2027, 5, 1), returned=True), TODAY) == 0
