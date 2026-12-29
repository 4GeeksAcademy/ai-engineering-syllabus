# Product

**For whom:** Raquel leads the support team of Kelvia, a company that answers the support tickets of online stores.

**The problem:** the tickets arrive as free text. Somebody had to read all of them to know which ones couldn't wait.

**What it does:** it gives each ticket a category, a priority, a short summary and a next action. It also writes a summary of the batch and a draft of a reply for each ticket. The values that are allowed are in `models.py`.

**What it doesn't do:** it doesn't send anything to the customers. A person from Raquel's team reads each draft and decides. When it can't get a valid answer, it says `needs_review`, and a person reads the ticket.

**When it's good enough:** Raquel decides with numbers: right answers, cost and latency in the golden set. A new version stays only if it's better.
