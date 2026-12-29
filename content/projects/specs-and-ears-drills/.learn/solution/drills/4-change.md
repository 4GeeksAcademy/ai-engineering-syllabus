# Drill 4: The change

The first version was finished: all the tasks are done. This morning, this message arrived:

> "Two things. The reminder of 24 hours is too late, people have already made other plans. **Let's do it 48 hours before.**
>
> And the cancellations: if there are **less than 24 hours left**, they can't cancel on the page any more. They have to call us, because we need to fill that time. Everything else stays the same."

1. **Edit the spec first.** Change the requirements that are no longer true, and add the ones that are missing
2. **Then the tasks.** Write `[ ]` in the ones that have to be done again, and change their text if it's necessary. Add the new ones. The ones that aren't affected stay as `[x]`
3. Complete the record

## Spec

- **R1** (always): The system shall save the animal, the owner, the reason and the time of each appointment.
- **R2** (event): When a person books an appointment, the system shall send a confirmation in 1 minute or less.
- **R3** (event): When there are 48 hours left until an appointment, the system shall send a reminder to the owner.
- **R4** (event): When a person cancels an appointment with 24 hours or more left, the system shall free its time.
- **R5** (unwanted): If the time is already taken, then the system shall reject the appointment and show the next 3 free times.
- **R6** (state): While there are less than 24 hours left until an appointment, the system shall show the phone of the clinic instead of the button "Cancel".

## Tasks

- [x] **T1** (R1): Write the model `Appointment`. Check: the test with a missing field fails with a clear message.
- [x] **T2** (R2): Send the confirmation. Check: the test finds one message after a booking.
- [ ] **T3** (R3): Change `needs_reminder(appointment, now)` to 48 hours. Check: the tests with 49, 48 and 47 hours pass.
- [x] **T4** (R3): Run the reminders each hour. Check: two runs in a row send only one message.
- [ ] **T5** (R4, R6): Change `cancel(appointment, now)`, so it rejects less than 24 hours. Check: the tests with 25, 24 and 23 hours pass.
- [ ] **T6** (R4, R6): Show the button "Cancel", or the phone if there are less than 24 hours left. Check: open the page with one appointment of each type.
- [x] **T7** (R5): Reject a time that is taken, and show 3 free ones. Check: the test books the same time twice.
- [ ] **T8** (R3): Decide what happens with the reminders on the day of the change, when an appointment has between 24 and 48 hours left. Check: the test finds one reminder for each appointment, not zero and not two.

## Record of the change

| # | What changes | Requirements | Tasks to do again or new | Tasks that stay, and why |
| --- | --- | --- | --- | --- |
| 1 | The reminder | R3: 48 instead of 24 | T3 again, T8 new | T4: it runs each hour, whatever the number of hours is |
| 2 | The cancellations | R4 has a condition now, and R6 is new | T5 and T6 again | T1, T2 and T7: they don't depend on how much time is left |
