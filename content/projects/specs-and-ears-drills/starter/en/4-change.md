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
- **R3** (event): When there are 24 hours left until an appointment, the system shall send a reminder to the owner.
- **R4** (event): When a person cancels an appointment on the page, the system shall free its time.
- **R5** (unwanted): If the time is already taken, then the system shall reject the appointment and show the next 3 free times.

## Tasks

- [x] **T1** (R1): Write the model `Appointment`. Check: the test with a missing field fails with a clear message.
- [x] **T2** (R2): Send the confirmation. Check: the test finds one message after a booking.
- [x] **T3** (R3): Write `needs_reminder(appointment, now)`. Check: the tests with 25, 24 and 23 hours pass.
- [x] **T4** (R3): Run the reminders each hour. Check: two runs in a row send only one message.
- [x] **T5** (R4): Write `cancel(appointment)`. Check: its time appears again in the free ones.
- [x] **T6** (R4): Show the button "Cancel" in each appointment. Check: open the page and cancel one.
- [x] **T7** (R5): Reject a time that is taken, and show 3 free ones. Check: the test books the same time twice.

## Record of the change

| # | What changes | Requirements | Tasks to do again or new | Tasks that stay, and why |
| --- | --- | --- | --- | --- |
| 1 | The reminder | | | |
| 2 | The cancellations | | | |
