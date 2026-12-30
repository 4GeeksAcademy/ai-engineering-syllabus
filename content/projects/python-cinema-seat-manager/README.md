# Cinema Seat Manager in Python

<!-- hide -->

By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

[![build by developers](https://img.shields.io/badge/build_by-Developers-blue)](https://4geeks.com)
[![4Geeks Academy](https://img.shields.io/twitter/follow/4geeksacademy?style=social&logo=x)](https://x.com/4geeksacademy)

_Estas instrucciones están [disponibles en español](./README.es.md)._

**Before you start**: 📗 [Read the instructions](https://4geeks.com/lesson/how-to-start-a-project) on how to start a coding project.

> We need you! These exercises are built and maintained collaboratively by people like you. If you find a bug 🐞 or a typo, please contribute and/or report it.

<!-- endhide -->

---

## 🎯 Your challenge

The Aurora is a neighborhood cinema with a single room: 8 rows, from A to H, with 10 seats each. Lucía sells the tickets and marks the seats on a printed map. On Saturday she sold the same seat twice, and when a customer called to cancel, she couldn't find whose seat it was.

She has a computer in the ticket office and needs a program with a menu:

> "I want to **see the room** at any time: `L` for free seats and `X` for taken ones.
>
> To **book**, I type the seat, like `B7`, and the name of the customer. If the seat is taken or doesn't exist, tell me and don't change anything.
>
> To **cancel**, I type the seat. Tell me whose booking it was, so I can check that I have the right person. If the seat was already free, tell me too.
>
> Before each movie I need to know **how many free seats there are in each row**, to place the groups.
>
> And I type fast: `b7` and `B7` are the same seat."

### What Lucía will see

These sessions are the exact behavior she approved. Your program must show the same messages.

**Session 1: book, cancel and book again**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): b7
Customer name: Ana
Seat B7 booked for Ana.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B7
Customer name: Luis
Seat B7 is already taken.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 1
    1  2  3  4  5  6  7  8  9 10
A   L  L  L  L  L  L  L  L  L  L
B   L  L  L  L  L  L  X  L  L  L
C   L  L  L  L  L  L  L  L  L  L
D   L  L  L  L  L  L  L  L  L  L
E   L  L  L  L  L  L  L  L  L  L
F   L  L  L  L  L  L  L  L  L  L
G   L  L  L  L  L  L  L  L  L  L
H   L  L  L  L  L  L  L  L  L  L

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B7
Booking of Ana for seat B7 cancelled.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B7
Seat B7 is already free. Nothing to cancel.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B7
Customer name: Luis
Seat B7 booked for Luis.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

**Session 2: seats and options that don't exist**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): B11
Customer name: Ana
Seat B11 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): J1
Customer name: Ana
Seat J1 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: B0
Seat B0 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 9
Choose a number from 1 to 5.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

The next movie starts at seven. Lucía would like to put the printed map away.

---

## 🌱 How to Start the Project

1. Create your own copy of the project: open the [python-hello template](https://github.com/new?template_name=python-hello&template_owner=4GeeksAcademy), choose a name, select **Public**, and create the repository.

2. Open **your** repository in one of these two ways:
   - **On your computer (recommended):** install [Git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/), clone your repository, and open the folder in your editor. The first time, `uv` also downloads the right version of Python.

     ```bash
     git clone <your-repository-url>
     ```

   - **GitHub Codespaces:** click _Code → Codespaces → Create codespace on main_. Everything is already installed.

3. Create `room.py`, which knows how the room works:

   ```python
   ROWS = "ABCDEFGH"
   SEATS_PER_ROW = 10
   FREE = "L"
   TAKEN = "X"


   def create_room():
       return [[FREE for number in range(SEATS_PER_ROW)] for letter in ROWS]
   ```

4. Create `display.py`, which knows how to show things on the screen:

   ```python
   from room import ROWS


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
   ```

5. Open `main.py` and replace its content with this code:

   ```python
   from display import show_room
   from room import create_room

   room = create_room()

   print("=== Cinema Seat Manager ===")
   print()
   show_room(room)
   ```

6. Run it from the terminal, in the project folder. It already works: it shows the empty room.

   ```bash
   uv run main.py
   ```

   ```text
   === Cinema Seat Manager ===

       1  2  3  4  5  6  7  8  9 10
   A   L  L  L  L  L  L  L  L  L  L
   B   L  L  L  L  L  L  L  L  L  L
   C   L  L  L  L  L  L  L  L  L  L
   D   L  L  L  L  L  L  L  L  L  L
   E   L  L  L  L  L  L  L  L  L  L
   F   L  L  L  L  L  L  L  L  L  L
   G   L  L  L  L  L  L  L  L  L  L
   H   L  L  L  L  L  L  L  L  L  L
   ```

📗 Detailed instructions: [How to start a coding project](https://4geeks.com/lesson/how-to-start-a-project)

---

## 💻 What You Need to Do

Your program keeps the information in two places:

- **`room`**, a list of lists: each row is a list with 10 seats. `room[1][6]` is seat `B7`, because positions start at 0.
- **`bookings`**, a dictionary: the key is the seat and the value is the customer, such as `{"B7": "Ana"}`.

Both must always say the same. If a seat has an `X` in the room but isn't in `bookings`, Lucía has a problem. To avoid it, use **one function for each operation**, and let that function change both.

| File | Its job |
| ---- | ------- |
| `room.py` | Create the room, check if a seat exists, count free seats |
| `bookings.py` | Book and cancel |
| `display.py` | Show the menu, the room and the free seats |
| `main.py` | Repeat the menu and call the other modules |

Work in stages. Each one leaves you with a program that works, so test it before you continue.

### Stage 1: The menu

- [ ] Show the five options and ask for one, until the user chooses `5`
- [ ] Option `1` shows the room
- [ ] Any other text shows `Choose a number from 1 to 5.`

**Expected output:**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 1
    1  2  3  4  5  6  7  8  9 10
A   L  L  L  L  L  L  L  L  L  L
B   L  L  L  L  L  L  L  L  L  L
C   L  L  L  L  L  L  L  L  L  L
D   L  L  L  L  L  L  L  L  L  L
E   L  L  L  L  L  L  L  L  L  L
F   L  L  L  L  L  L  L  L  L  L
G   L  L  L  L  L  L  L  L  L  L
H   L  L  L  L  L  L  L  L  L  L

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: x
Choose a number from 1 to 5.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Stage 2: Book a seat

- [ ] Write a function that says if a seat exists. Rows go from A to H and seats from 1 to 10
- [ ] Create `bookings.py` with a function that books a seat: it changes the room, saves the customer and returns the message
- [ ] Reject taken seats and seats that don't exist, without changing anything
- [ ] Accept lowercase letters. `"b7".upper()` gives you `"B7"`

**Expected output:**

```text
=== Cinema Seat Manager ===

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): c1
Customer name: Luis
Seat C1 booked for Luis.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): C1
Customer name: Ana
Seat C1 is already taken.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 2
Seat (for example B7): Z3
Customer name: Ana
Seat Z3 does not exist.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Stage 3: Cancel a booking

- [ ] Write a function that frees the seat, removes the booking and returns a message with the name of the customer
- [ ] If the seat is already free, return the message and change nothing

**Expected output**, after booking `C1` for Luis:

```text
1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: c1
Booking of Luis for seat C1 cancelled.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 3
Seat to cancel: C1
Seat C1 is already free. Nothing to cancel.

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Stage 4: Free seats by row

- [ ] Write a function in `room.py` that returns a dictionary with the free seats of each row
- [ ] Show each row and the total

**Expected output**, after booking `A1`, `A2` and `H10`:

```text
1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 4
Row A: 8 free
Row B: 10 free
Row C: 10 free
Row D: 10 free
Row E: 10 free
Row F: 10 free
Row G: 10 free
Row H: 9 free
Total: 77 free

1. Show the room
2. Book a seat
3. Cancel a booking
4. Count free seats by row
5. Exit
Choose an option: 5
Goodbye!
```

### Check your work

- [ ] Run both sessions and compare your output with them
- [ ] Book `A1` and show the room: only one `X` should appear. If the whole column changes, your rows are the same list
- [ ] Try the seats `B0`, `B-1`, `J1`, `B07` and an empty text. None of them exists
- [ ] Cancel a seat and book it again for another person

### Extra challenge (optional)

Add an option that finds the first two free seats next to each other in the same row.

⚠️ **IMPORTANT:** Use only what you have learned so far: variables, conditionals, loops, functions, modules, lists, tuples, sets and dictionaries. Files and classes are outside the scope of this project: the bookings are lost when you close the program.

⚠️ **IMPORTANT:** Write the code yourself. You can use AI to ask questions and to move forward when you get stuck, but don't ask it to write the code for you. This is practice for your own reasoning.

> Note: To turn `B7` into positions, remember that a text works like a list: `"B7"[0]` is `"B"` and `"B7"[1:]` is `"7"`. `"ABCDEFGH".index("B")` gives you `1`.
>
> Note: `int()` stops the program if the text is not a number. Check that the seat exists before you use it. You can compare it with the names of the real seats, one by one.

---

## ✅ What We Will Evaluate

- [ ] The program runs with `uv run main.py`, and the five options of the menu work
- [ ] The messages match the sample sessions
- [ ] A taken seat and a seat that doesn't exist are rejected without changing anything
- [ ] Canceling a free seat shows a message and changes nothing
- [ ] A canceled seat can be booked again
- [ ] The room and the dictionary always match
- [ ] Each row is an independent list
- [ ] The code is organized in modules, with one function per operation

> Note: The extra challenge and an empty customer name are not evaluated.

---

## 📦 How to Submit

**What you submit:** the URL of your GitHub repository.

1. **Update your repository.** Push your latest changes and check on GitHub that `main.py`, `room.py`, `bookings.py` and `display.py` are there.

   These steps are an example. `git status` shows the files that you changed: write their names instead of `<your-files>`:

   ```bash
   git status
   git add <your-files>
   git commit -m "Add cinema seat manager"
   git push
   ```

2. **Check that it is public.** Open the URL in a private browser window. If you can see your code, your reviewer can too.

3. **Submit it on 4Geeks.com.** On this project's page, click the **submit button** (paper plane icon) in the bottom-right corner, paste the URL, check the confirmation box, and click **Update assignment**.

---

This and many other projects are built by students as part of the [Career Programs](https://4geeks.com/compare-programs) at [4Geeks Academy](https://4geeks.com). By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/ai-engineering-syllabus/graphs/contributors). Find out more about [AI Engineering](https://4geeks.com/en/career-programs/ai-engineering) and [Agents and Automations with AI](https://4geeks.com/en/career-programs/agents-and-automations-with-artificial-intelligence).
