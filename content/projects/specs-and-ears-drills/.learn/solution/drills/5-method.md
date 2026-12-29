# Drill 5: Which method?

| Method | You begin with... | It's finished when... |
| --- | --- | --- |
| **SDD**, guided by a spec | A description of the behavior that you want | The behavior is the one of the spec |
| **GDD**, guided by a goal | Something that already says if it's right or not, such as tests that can't change | The tests are green |
| **ODD**, guided by an outcome | A number that you want to improve, without knowing how | The number reaches the target, or you decide to stop |

Write the method that you would begin with, and the reason. In a real project they are mixed, so the reason is worth more than the name.

| # | Situation | Method | Reason |
| --- | --- | --- | --- |
| 1 | The clinic wants to book appointments for two animals at the same time. Nobody has written yet how it works | SDD | First you have to decide the behavior: one time or two, and what happens if there's only one free |
| 2 | The module of the calendar works and has 40 tests, but nobody understands it. You want to write it again without changing what it does | GDD | The 40 tests already say what is right. The goal is to change the code and keep them green |
| 3 | A model classifies the messages by urgency. It gets 7 of 10 right, and you want 9 | ODD | There is a number and a target, but nobody knows which change will improve it. You try, measure and decide |
| 4 | There's a bug: on the last day of the month, the reminders aren't sent. You have a test that shows it | GDD | The test that fails is the goal. It's finished when it passes and the others still pass |
| 5 | Two teams will build at the same time the page and the program that saves the data | SDD | The two teams need the same description before they begin, or the parts won't fit |
| 6 | 30% of the people begin to book and don't finish. Nobody knows why | ODD | You know the number that you want to improve, not the cause. First you look for it |
