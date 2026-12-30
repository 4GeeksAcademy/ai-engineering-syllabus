# Drill 1: From vague to EARS

Write one requirement for each sentence. Between the parentheses, write its pattern: `always`, `event`, `state`, `unwanted` or `optional`. There are two of each one.

The sentences don't have all the data. Decide it yourself: a number, a time, a person. In real life, you would ask.

Example, from another program:

> "The library should answer fast."
>
> - **R0** (event): When a person searches for a book, the system shall show the results in 2 seconds or less.

"Each appointment needs its data."

- **R1** (always): The system shall save the animal, the owner, the reason and the time of each appointment.

"The data of the people is private."

- **R2** (always): The system shall show the phone and the address of an owner only to the staff of the clinic.

"The confirmation should arrive fast."

- **R3** (event): When a person books an appointment, the system shall send a confirmation in 1 minute or less.

"Tell people before their appointment, because they forget it."

- **R4** (event): When there are 24 hours left until an appointment, the system shall send a reminder to the owner.

"At night, people write to us and nobody answers."

- **R5** (state): While the clinic is closed, the system shall answer the first message of each person with the opening hours and the emergency phone.

"We can't give appointments with a vet who is on holiday."

- **R6** (state): While a vet is on holiday, the system shall not offer any time with that vet.

"Sometimes two people choose the same time."

- **R7** (unwanted): If the time is already taken, then the system shall reject the appointment and show the next 3 free times.

"Some messages don't arrive, and we don't know it."

- **R8** (unwanted): If a message isn't delivered after 3 attempts, then the system shall add the owner to the list of calls of the reception.

"Some of our clinics also treat exotic animals."

- **R9** (optional): Where the clinic treats exotic animals, the system shall ask for the species before it shows the times.

"Online payment would be nice in the clinics that have it."

- **R10** (optional): Where the clinic has online payment, the system shall add a payment link to the confirmation.
