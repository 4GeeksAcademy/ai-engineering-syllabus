# Drill 3: Spec, plan or task

## Part A

- **Spec:** what the system does, seen from outside. It would still be true with another technology.
- **Plan:** how you will build it: parts, tools and decisions.
- **Task:** a small piece of work that you can finish and check.

Write `spec`, `plan` or `task`.

| # | Sentence | Which one? |
| --- | --- | --- |
| 1 | When a person cancels, the system shall free that time | |
| 2 | The appointments are saved in a JSON file | |
| 3 | Write the function `free_times(day)` and its test | |
| 4 | The system shall not show the phone of an owner to other owners | |
| 5 | The messages are sent from one single module, `messages.py` | |
| 6 | Add the field `reason` to the model `Appointment` | |
| 7 | An appointment lasts 20 minutes, and 40 if it's the first one | |
| 8 | Pydantic validates the data of the form | |
| 9 | Change the text of the button from "Send" to "Book" | |
| 10 | If a message isn't delivered, then the system shall show it in the list of calls | |
| 11 | The rules of the calendar don't know anything about the messages | |
| 12 | Prepare 5 example appointments for the tests | |

## Part B

Write between 3 and 5 tasks for this requirement. Each one says which requirement it comes from and how to check it.

- **R1** (event): When a person cancels an appointment, the system shall free its time and send a message to the owner.

The format of a task:

> - [ ] **T0** (R0): Write the function that searches for a book by its title. Check: the test `test_search_finds_a_book` passes.

