from room import ROWS, count_free_by_row


def show_menu():
    print()
    print("1. Show the room")
    print("2. Book a seat")
    print("3. Cancel a booking")
    print("4. Count free seats by row")
    print("5. Exit")


def show_room(room):
    header = "  "
    for number in range(1, len(room[0]) + 1):
        header += f"{number:>3}"
    print(header)
    for index, row in enumerate(room):
        line = f"{ROWS[index]} "
        for seat in row:
            line += f"{seat:>3}"
        print(line)


def show_free_seats(room):
    total = 0
    for letter, free in count_free_by_row(room).items():
        print(f"Row {letter}: {free} free")
        total += free
    print(f"Total: {total} free")
