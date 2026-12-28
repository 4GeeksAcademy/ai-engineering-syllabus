# Hotel Key Board: Nested Lists and a Dictionary (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `python-cinema-seat-manager`. It uses the same ideas in a different story: a list of lists, a dictionary that must match it, and one function per operation. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A small hotel has 3 floors with 4 rooms each. The receptionist wants to see which rooms are taken and who is in each one. Room `203` is on floor 2 and is the third room.

### Scope note

This is smaller than the student project, on purpose:

- 3 × 4 rooms instead of 8 × 10 seats.
- Two operations, check in and show, instead of four.
- No menu: call the functions one after another.
- No check out. Leave it for the discussion.

---

## What to build

- [ ] `create_hotel()` returns a list of lists with `"-"` in every room
- [ ] `show_hotel(hotel)` prints one line per floor
- [ ] `check_in(hotel, guests, floor, room, name)` marks the room with `"#"`, saves the guest and returns a message
- [ ] Reject a taken room and a room that doesn't exist

Start with `[["-"] * 4] * 3` on purpose. Check in one guest and let the class see that the three floors change. Then fix it.

Suggested pace: 8 minutes for the list of lists, 10 for checking in, 7 for questions.

---

## Verify together

- [ ] Room 203 is `hotel[1][2]`
- [ ] After checking in room 203, only floor 2 changes
- [ ] Room 200 is rejected. Without the check, position `-1` would be the last room
- [ ] Checking in room 203 again changes neither the list nor the dictionary

---

## Discussion questions

1. What could go wrong if one part of the program changes `hotel` and another part changes `guests`?
2. Why does position `-1` not give an error?
3. What must `check_out` change, and in which order would you do the checks?
