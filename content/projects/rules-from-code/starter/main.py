"""Show the state of the library: uv run main.py 2027-03-15."""

import sys
from datetime import date

from loans import LoanError, days_late, lend_bike
from messages import send_reminder
from prices import calc, show_price
from report import loans_this_month
from storage import load_bikes, load_loans


def main() -> None:
    """Show the bikes, the reminders and the numbers of the month."""
    today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    bikes = load_bikes()
    loans = load_loans()

    print(f"=== Ruta Norte, {today} ===")
    for bike in bikes:
        week = show_price(calc(bike.day_price_cents, 7, 0))
        print(f"{bike.id} | {bike.model} | {bike.status} | {week} a week")

    print("\nReminders:")
    for loan in loans:
        late = days_late(loan, today)
        # Two days of courtesy, and nothing on Sundays
        if late > 2 and today.weekday() != 6:
            send_reminder(loan, late)

    print("\nA new loan:")
    try:
        lend_bike(bikes[2], "L-005", "Iris", "555-0105", today)
    except LoanError as error:
        print(f"Not possible. {error}")

    print(f"\nLoans this month: {loans_this_month(today)}")


if __name__ == "__main__":
    main()
