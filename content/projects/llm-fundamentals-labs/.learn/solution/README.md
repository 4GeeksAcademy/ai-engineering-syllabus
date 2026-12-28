# LLM Fundamentals Labs - Reference Solution

Four files with code, and the answer key of the six labs:

- [`lab1_tokens.py`](./lab1_tokens.py)
- [`lab2_temperature.py`](./lab2_temperature.py)
- [`lab3_context.py`](./lab3_context.py)
- [`lab4_cost.py`](./lab4_cost.py)

To run them, copy these files and the content of [`starter/`](../../starter) to a project created from `python-hello`, and complete `.env`:

```bash
uv add openai tiktoken python-dotenv
uv run lab1_tokens.py
```

Labs 1 and 2 use 12 calls. Labs 3 and 4 don't need a key.

## Answer key

### Lab 1

| Text | Characters | Words | Tokens |
| ---- | ---------- | ----- | ------ |
| English | 53 | 11 | 12 |
| Spanish | 56 | 11 | 12 |
| Code | 55 | 6 | 14 |
| Emojis | 20 | 5 | 12 |

The local count of the complete prompt is 19 tokens in both languages. The count of the service depends on the model, and it's normally higher: it adds tokens to separate the messages, and each family divides the text in its own way.

### Lab 2

There isn't one correct number. Normally, temperature 1 gives more different answers. Two different answers with temperature 0 are also possible, and a good report says so.

### Lab 3

| Budget | Messages | Tokens | First message after the system one |
| ------ | -------- | ------ | ---------------------------------- |
| 200 | 4 | 155 | `A week has gone by...` |
| 400 | 8 | 360 | The one that has the order number |

With 200 tokens, the order number is lost. Good ideas so it isn't: put it in the system message, save a summary, or look it up again.

### Lab 4

| Model | One call | One month |
| ----- | -------- | --------- |
| Small | $0.00012 | $2.88 |
| Medium | $0.00096 | $23.04 |
| Large | $0.00480 | $115.20 |

Large costs 40 times more than Small. In the three models, the 150 tokens that the model writes cost more than the 600 that it receives.

### Lab 5

| Answer | Label | Why |
| ------ | ----- | --- |
| 1 | `format drift` | 36 is right, but it had to be only a number |
| 2 | `reasoning error` | 11:40 plus 35 minutes is 12:15 |
| 3 | `hallucination` | The text doesn't mention a warranty |
| 4 | `refusal` | "Kill a process" is a normal task |
| 5 | `truncation` | It ends in the middle of step 4 |
| 6 | `stale knowledge` | 1.40 was the price until January |
| 7 | `format drift` | The data is right, but it isn't JSON |
| 8 | `hallucination` | `math.round_to` doesn't exist |
| 9 | `reasoning error` | It has the order right, and the conclusion wrong |
| 10 | `refusal` | It's a normal review |
| 11 | `truncation` | The JSON is cut |
| 12 | `stale knowledge` | The director changed last month |

### Lab 6

| Case | Choice | Why |
| ---- | ------ | --- |
| A | No model | It's an exact calculation |
| B | Small model | Short and simple, many times |
| C | Large model | A long text, and the writing matters |
| D | Reasoning model | Many restrictions that depend on each other |
| E | No model | It's one line of code |
| F | Small model | Simple, and it has to be fast |

## Key decisions

- **`llm.py` is given to the students.** Connecting to a model is the topic of the next project. Here they study its answers.
- **`fit` stops at the first message that doesn't fit.** If it skipped it and continued, the conversation would have a hole.
- **The prices are invented**, so the results don't expire and everybody can compare them.

## Common mistakes

| What you see | Likely cause |
| ------------ | ------------ |
| `fit` returns 7 messages with 400 tokens | `fit` doesn't return the system message |
| The messages are in reverse order | `reversed` is missing at the end of `fit` |
| $2,880,000 a month | It didn't divide by one million |
| Answer 11 is labelled `format drift` | The JSON isn't valid because it's cut: the cause is `truncation` |
| Answer 6 or 12 is labelled `hallucination` | It wasn't invented: it was true before |
| There are 20 calls and lab 2 isn't finished | A program was run several times. The answers are in `logs/calls.jsonl` |

## Reviewing a different solution

The numbers of labs 3 and 4 and the 12 labels are fixed. In lab 6, accept another option if its reason is good: a small model can be enough for C, for example, if somebody reviews the text. Cases A and E can't use a model.

Don't lower the evaluation for a wrong prediction. If all of them are exactly right, ask how they were made.
