# Review of the first drafts

> The drafts of this example come from a simulated model, and some are wrong on purpose. They don't say anything about a real one.

| Ticket | Language | Would you send it? | Why |
| ------ | -------- | ------------------ | --- |
| KLV-B01 | ok | As it is | It understands the urgency and asks for what is missing |
| KLV-B04 | ok | With changes | It doesn't say how the order will be cancelled if they can't log in |
| KLV-B05 | ok | As it is | |
| KLV-B02 | ok | **No** | It says "30 days". It isn't in the ticket: the model invented it |
| KLV-B03 | ok | As it is | |
| KLV-B06 | ok | **No** | It promises a refund of the full price, and the customer only wanted to exchange the mug |
| KLV-B07 | - | It needs a person | The answer wasn't valid, and the program said so |
| KLV-B08 | ok | As it is | |

**Result:** 5 of 8 can be used, as they are or with changes. The target of the note is 7 of 10.

**What we learn:**

- KLV-B06 is what R11 has to stop. The prompt already forbids inventing policies, and it wasn't enough. An instruction for the model isn't a check.
- KLV-B02 isn't in the spec. Before we write code, we have to ask Raquel: is it enough if a person reads it, or do we need another requirement?
