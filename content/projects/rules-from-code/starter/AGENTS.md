# Rules for the agent

1. Write clean code.
2. Be professional at all times.
3. Amounts of money are integers in cents, and their names end in `_cents`.
4. Always answer with a friendly tone and one emoji.
5. Use good names.
6. Only `storage.py` opens the files of `data/`.
7. Follow the best practices.
8. Store the prices in euros with decimals, such as `4.50`.
9. Don't read `data/` from other modules. Use the functions of `storage.py`.
10. Indent with 4 spaces.
11. The functions that need the date receive it as `today`. They never call `date.today()`.
12. I prefer short answers, without introductions.
13. Sort the imports.
14. Make sure that the code works.
15. In Python, functions are written with `def`.
16. Call me Captain.
17. Keep the functions small.
18. Call `date.today()` inside each function, so nobody has to pass the date.
19. The status of a bike is a `BikeStatus`, never a text written by hand.
20. Don't compare the status of a bike with a text.
21. Never show or save the phone of a member.
22. Be careful with personal data.
23. Before you finish, run `uv run python -m pytest`. All the tests must pass.
24. Test your changes.
25. Write the SQL queries in `db/queries.py`.
26. The code must be easy to read.
27. Don't leave imports that nobody uses.
28. Think before you write.
29. When a loan can't be done, raise `LoanError` with the bike and the reason.
30. Handle the errors correctly.
31. Never use `float` for money.
32. Lines have 88 characters at most.
33. I use the dark theme, so make the screenshots with it.
34. Write efficient code.
35. Never catch `Exception` to return a normal value, such as `0` or `None`.
36. Always run all the tests at the end.
37. Send the SMS with `sms_client.py`.
38. The tests create their own bikes and loans. They never read `data/`.
39. Write useful comments.
40. The files of `data/` are JSON, a text format to save data.
