from room import FREE, TAKEN, get_position, is_valid_seat


def book_seat(room, bookings, code, customer):
    if not is_valid_seat(code):
        return f"Seat {code} does not exist."
    if code in bookings:
        return f"Seat {code} is already taken."
    row, column = get_position(code)
    room[row][column] = TAKEN
    bookings[code] = customer
    return f"Seat {code} booked for {customer}."


def cancel_seat(room, bookings, code):
    if not is_valid_seat(code):
        return f"Seat {code} does not exist."
    if code not in bookings:
        return f"Seat {code} is already free. Nothing to cancel."
    row, column = get_position(code)
    room[row][column] = FREE
    customer = bookings.pop(code)
    return f"Booking of {customer} for seat {code} cancelled."
