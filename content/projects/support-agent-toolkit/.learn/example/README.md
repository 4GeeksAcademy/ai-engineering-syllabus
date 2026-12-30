# The Lost Property Office (Class Example)

> **For instructors:** Short live demo (about 25 minutes) for `support-agent-toolkit`. It uses the same ideas in a different story: a skill that guesses, the same skill when it asks, and a description that activates for the wrong thing. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

The lost property office of a train station has a skill to register the objects that people find. The first version is this one:

```text
---
name: register-object
description: Helps with lost objects.
---

Register the object with its date, its place and its value.
```

Yesterday it registered an umbrella with a value of 15 euros. Nobody had said how much it cost.

### Scope note

This is smaller than the student project, on purpose:

- One skill, without a command and without a public skill.
- The activation is simulated by the group: a real agent isn't necessary.
- There are no evaluations and no Pull Request.

---

## What to build

Nothing to install. No key is needed.

First, the group says which data the agent had to invent. Then, rewrite the skill together:

```text
---
name: register-object
description: Registers an object that somebody has found in the station. Use it when a person brings something or says that they have found it. Don't use it to look for an object that somebody has lost.
---

Inputs, all of them from the person: what it is, where it was and when. The value is never written: a person decides it.

1. If an input is missing, ask for it and wait.
2. Add one line to `objects.csv`.

Output: one line, `object,place,date`.

Acceptance criteria: the line has only what the person said.

If the object is a document with a name, don't copy the name. Write "document" and tell the person in charge.
```

Now, half of the group is the agent. They only see the **description**. The other half reads these requests, and the "agent" says if it would open the skill:

```python
REQUESTS = [
    ("I found these keys on platform 3", True),
    ("Somebody left a green suitcase on the 9:40 train", True),
    ("I lost my umbrella yesterday. Do you have it?", False),
]

ANSWERS = [True, True, True]  # What the group said with the first description

for (request, expected), answer in zip(REQUESTS, ANSWERS):
    result = "ok" if answer == expected else "change the description"
    print(f"{result} | {request}")
```

- [ ] Do it first with "Helps with lost objects." and write the answers in `ANSWERS`
- [ ] Repeat it with the new description
- [ ] Add a request of the group that is difficult to decide

Suggested pace: 7 minutes to find what was invented, 8 for the new skill and 10 for the activation.

---

## Verify together

With the first description, the group usually answers "yes" to everything:

```text
ok | I found these keys on platform 3
ok | Somebody left a green suitcase on the 9:40 train
change the description | I lost my umbrella yesterday. Do you have it?
```

- [ ] The third request talks about a lost object, but it needs another task
- [ ] To fix it, the description changes. The steps don't, because the agent hasn't read them yet

---

## Discussion questions

1. The agent proposes: "The umbrella probably costs 15 euros. Is that right?" Why is it still a problem, even if it asks?
2. Would you do the same with a command, `/register-object`? What would you gain, and what would you lose?
3. You find a public skill called `lost-and-found`, with 20,000 installations. What do you read first?
