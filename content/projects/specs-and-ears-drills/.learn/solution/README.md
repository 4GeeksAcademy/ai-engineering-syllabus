# Specs and EARS Drills - Reference Solution

- [`drills/`](./drills): the five drills, finished. `check.py` says `ok` in all of them
- [`REVIEW.md`](./REVIEW.md): an example of the review

The student's answers will be different. `check.py` looks at the form: the pattern, one single `shall`, the vague words, the IDs, and that each task has its requirement and its check. **It doesn't know if the content is good.** That's what this page is for.

## Drill 1

| Pattern | Sentences |
| ------- | --------- |
| `always` | Data of the appointment, privacy |
| `event` | Confirmation, reminder |
| `state` | Closed at night, vet on holiday |
| `unwanted` | The same time, a message that doesn't arrive |
| `optional` | Exotic animals, online payment |

Some sentences fit in another pattern: "at night, people write to us" can be an `event` ("When a message arrives while the clinic is closed..."). Accept it if the requirement can be checked, although the count of two for each pattern then has to be completed with another one.

The difference that causes more doubts: `event` happens in a moment, `state` lasts, and `unwanted` is something that nobody wants to happen.

## Drill 2

The musts of the solution are to book, to cancel, not to repeat a time and to confirm. Without the fourth one, people call to ask if it worked. Accept another one if its reason talks about the calls. "It would be nice" isn't a reason.

## Drill 3

| Type | Sentences |
| ---- | --------- |
| Spec | 1, 4, 7, 10 |
| Plan | 2, 5, 8, 11 |
| Task | 3, 6, 9, 12 |

7 is the most difficult one: it doesn't have `shall`, but it describes what a person sees. 11 seems a requirement, but nobody outside the program can notice it.

## Drill 4

| Change | Spec | Do again or new | They stay |
| ------ | ---- | --------------- | --------- |
| 48 hours | R3 | T3, and T8 is new | T4: how often it runs doesn't depend on the number of hours |
| Less than 24 hours | R4 with a condition, and R6 new | T5 and T6 | T1, T2 and T7 |

T8 is the one that almost nobody writes: on the day of the change, there are appointments between 24 and 48 hours away. Will they receive a reminder? Not writing it isn't a mistake, but it's a good question for the review.

## Drill 5

1 SDD, 2 GDD, 3 ODD, 4 GDD, 5 SDD, 6 ODD. Read the reason before the name. For example, 4 can begin with SDD if the student says that nobody has decided what should happen on the last day of the month.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| "The system shall work correctly" | It changed the form, but not the idea. Ask how they would check it |
| "The system shall use PostgreSQL" | It's a plan, not a spec |
| "When there is an error, the system shall handle it" | It doesn't say which error or what a person sees |
| All the ideas are `must` or `could` | They didn't dare to say no. Ask what they would remove if there were only one week |
| R3 says 24 hours, and there's a new task that says 48 | They changed the code before the spec. Now the two say different things |
| All the tasks of drill 4 are `[ ]` | They do everything again to be safe. The record has to say why each one stays or not |
| `REVIEW.md` says "everything is fine" | There was no review. Ask for one example for each question |
