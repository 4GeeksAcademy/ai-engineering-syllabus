# Cinema Seat Manager in Python - Reference Solution

Four modules that cover every requirement in the project README, using only variables, conditionals, loops, functions, modules and collections:

- [`room.py`](./room.py): create the room, check seats, count free seats
- [`bookings.py`](./bookings.py): book and cancel
- [`display.py`](./display.py): menu, room and free seats
- [`main.py`](./main.py): menu loop

Copy the four files to a project created from `python-hello` and run `uv run main.py`.

## Key decisions

- **Two structures, one function per operation.** `book_seat` and `cancel_seat` are the only functions that change `room` and `bookings`, and they always change both.
- **The checks come first.** Nothing changes until the seat is known to exist and to be free, or taken when canceling.
- **`is_valid_seat` compares the text with the 80 real names.** This rejects `B0`, `B-1`, `J1`, `B07` and an empty text without converting anything to a number, so `int()` can't fail later. With a check based on numbers, `B07` could be booked while `B7` is taken.
- **The functions return messages and `main.py` prints them.** This makes them easy to test.
- **`create_room` builds each row inside the comprehension.** `[["L"] * 10] * 8` would repeat the same row 8 times.
- **The free seats are counted from the room**, not kept in another variable that could be wrong.

## Expected results

| Action | Result |
| ------ | ------ |
| Book `b7` for Ana | `Seat B7 booked for Ana.` |
| Book `B7` again | `Seat B7 is already taken.` |
| Book `B11`, `B0`, `B-1`, `J1`, `B07` | `Seat ... does not exist.` |
| Cancel `B7` | `Booking of Ana for seat B7 cancelled.` |
| Cancel `B7` again | `Seat B7 is already free. Nothing to cancel.` |
| Book `B7` for Luis | `Seat B7 booked for Luis.` |

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| Booking `A1` marks the whole first column | All the rows are the same list |
| `B7` marks seat `B8` | Missing `- 1` when turning the number into a position |
| `B0` books the last seat of the row | Position `-1` is valid in a list, so the seat was not checked |
| `KeyError` when canceling | The booking is removed without checking that it exists |
| A canceled seat still shows `X` | Only the dictionary was changed |

## Reviewing a different solution

Accept other keys for the dictionary, such as the tuple `(1, 6)`, and other ways to check the seat. The program may also check the seat before asking for the name. What matters is that the messages match and that the room and the dictionary never disagree.
