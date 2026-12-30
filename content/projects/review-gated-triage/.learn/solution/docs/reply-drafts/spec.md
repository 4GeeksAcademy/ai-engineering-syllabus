# Spec: reply drafts

## Goal

A person from the support team receives a draft for each ticket and decides what to do with it. The program never talks to a customer.

## Decisions

| What wasn't clear in the request | What Raquel answered |
| -------------------------------- | -------------------- |
| "Somebody will read it, or at least the difficult ones" | All of them, always |
| "It has to be fast" | The most urgent ones first. The batch can take two minutes |
| "Sound like us" | 3 short paragraphs, without the name of the customer, signed by the team |
| "In their language, if it can" | Yes, the one of the ticket |
| Tickets that ended as `needs_review` | A person writes them from zero |
| "It can't promise refunds" | A promise is any sentence that says that the customer will receive money, or has already received it. In doubt, a person decides |

### What is a promise, for R11

| | English | Spanish |
| --- | --- | --- |
| **A promise** | "We will refund the full price", "Your refund is on its way" | "Te devolveremos el dinero", "Ya hemos hecho el reembolso" |
| **A promise with a condition is also a promise** | "If you send us a photo, we'll refund it" | "Te devolveremos el dinero si hay un error" |
| **It only mentions it** | "You asked for a refund", "We'll check if you can have a refund", "We can't confirm a refund yet" | "Has pedido un reembolso", "Vamos a comprobar si te corresponde un reembolso" |

**Not decided:** a voucher or a discount isn't money, so R11 doesn't look for it. Raquel has to say if a person should read those too.

**Known limit:** the program looks for words. A promise with words that aren't in `refunds.py` can pass. That's why a person still reads all the drafts.

## Requirements

| ID | Requirement | How it's checked |
| --- | --- | --- |
| R1 | When a ticket has a valid triage, the program shall write one draft with one call to the model | `test_r1` |
| R2 | The program shall give the model the text of the ticket and its triage | `test_r2` |
| R3 | If the ticket doesn't have some information that the reply needs, then the draft shall ask for it and list it in `missing_info` | `test_r3` checks that the list is kept. A person checks the text |
| R4 | If a ticket has no valid triage, then the program shall mark it as `needs_person` without calling the model | `test_r4` |
| R5 | If the answer isn't a valid draft, of 900 characters at most, then the program shall mark the ticket as `needs_person` without a second call | `test_r5` |
| R6 | If the model doesn't answer in 30 seconds, then the program shall mark the ticket as `needs_person` and continue with the others | `test_r6`. The 30 seconds are in `client.py` |
| R7 | The program shall show the drafts by priority: `HIGH`, `MEDIUM`, `LOW`, and at the end the ones without a triage | `test_r7` |
| R8 | The program shall write in the log the cost and the tokens of each call, without the text of the ticket or of the draft | `test_r8` |
| R9 | The program shall save the results only in `output/drafts.json` | `test_r9`, and nothing in the code sends messages |
| R10 | The draft shall be in the language of the ticket | A person, in `review.md` |
| R11 | If a draft says that the customer will receive money, or has already received it, then the program shall mark the ticket as `needs_person`, with the reason and without the draft | `test_r11` and `tests/test_refunds.py` |

## Out of this version

Sending messages, saving the changes that people make, and writing drafts for tickets without a triage.
