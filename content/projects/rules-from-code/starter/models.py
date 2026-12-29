"""The data of the library: bikes and loans."""

from dataclasses import dataclass
from datetime import date
from enum import StrEnum


class BikeStatus(StrEnum):
    """The only situations that a bike can be in."""

    AVAILABLE = "AVAILABLE"
    ON_LOAN = "ON_LOAN"
    IN_REPAIR = "IN_REPAIR"


@dataclass
class Bike:
    """A bike and what one day costs."""

    id: str
    model: str
    status: BikeStatus
    day_price_cents: int


@dataclass
class Loan:
    """A bike that a member has taken."""

    id: str
    bike_id: str
    member_name: str
    member_phone: str
    start_date: date
    due_date: date
    returned: bool = False
