ROWS = "ABCDEFGH"
SEATS_PER_ROW = 10
FREE = "L"
TAKEN = "X"


def create_room():
    return [[FREE for number in range(SEATS_PER_ROW)] for letter in ROWS]


def is_valid_seat(code):
    for letter in ROWS:
        for number in range(1, SEATS_PER_ROW + 1):
            if code == f"{letter}{number}":
                return True
    return False


def get_position(code):
    return ROWS.index(code[0]), int(code[1:]) - 1


def count_free_by_row(room):
    free = {}
    for index, letter in enumerate(ROWS):
        free[letter] = room[index].count(FREE)
    return free
