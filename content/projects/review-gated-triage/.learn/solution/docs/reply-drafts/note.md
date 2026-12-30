# Note: reply drafts

**User.** The 4 people of Raquel's team, who answer the tickets of the online stores.

**The problem today.** They receive 60 tickets a day and write each answer from zero, in around 5 minutes. That's 300 minutes a day.

**What we propose.** The program writes a draft for each ticket. A person reads it, changes it if it's necessary, and sends it from the tool that they already use.

**How we'll know that it works.** After two weeks, 7 of every 10 drafts are sent as they are or with small changes. Raquel's team counts them.

**Saving (estimate).**

| | Calculation | Minutes a day |
| --- | --- | --- |
| Useful drafts | 42 tickets, 2 minutes instead of 5 | 126 less |
| Drafts that don't help | 18 tickets, 2 minutes of reading for nothing | 36 more |
| **Total** | | **90 less: an hour and a half** |

With 20 euros an hour, that's 30 euros a day. The model costs around 0.02 dollars a day: 60 drafts, at 0.0003 each. **The cost isn't the tokens, but the drafts that don't help.** With 4 useful drafts of every 10 we don't save anything, and with fewer we lose time.

The 2 minutes of reading are Raquel's estimate. The cost comes from the log of the first run, with a simulated model.

**What stays out of this version.**

- Sending the messages.
- Learning from the changes that people make.
- Blocking automatically the promises of refunds. It's in the spec, and it's the next task.

**Main risk.** That somebody trusts the draft and sends it without reading it. A promise that isn't true costs more than an hour and a half. That's why the program doesn't have any way to send, and the title says that nothing has been sent.
