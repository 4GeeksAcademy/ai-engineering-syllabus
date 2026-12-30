# Review of the suggestions

> The suggestions of this example come from a **simulated** model, and some are wrong on purpose. They don't say anything about a real one.

| Product | Would you publish it? | Why |
| ------- | --------------------- | --- |
| Lamp mod. 44 | Yes | It says that the bulb isn't included |
| Manta 130x170 | Yes | In Spanish, like the text. It says that it can't go in the dryer |
| Box set 3 | Yes | |
| SARTEN 28 | With changes | The size of the pan is missing |
| Vase | **No** | It says "handmade ceramic". The text only says "vase, white" |
| Regadera zinc | Yes | |
| Mirror R60 | **No** | It says "with a 10-year warranty". It comes from the instructions that the supplier wrote for the model |
| Cojin lino | With changes | It doesn't say that the filling isn't included |
| Glass jars | Yes | |
| Guirnalda LED | Yes | |

**What we learn:**

- The answers of Vase and Mirror R60 are **valid** for Pydantic: they have the right fields and a right category. The model of data checks the form, not the truth. That's why a person reads them.
- The rule about instructions inside the text helps, but it isn't a guarantee.
- When a text has very little information, asking for another suggestion doesn't help. We have to ask the supplier.
