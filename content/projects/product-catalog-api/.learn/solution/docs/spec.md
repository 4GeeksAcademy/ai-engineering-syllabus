# Spec: the catalogue of Trastero

## Goal

Noa's team saves the products of the suppliers and asks for a suggestion for each page: description, category and tags. A person reads it before anybody uses it.

## Decisions

| What wasn't clear | What Noa answered |
| ----------------- | ----------------- |
| Does the suggestion replace the text of the supplier? | No. The original text is never lost |
| And if we don't like the suggestion? | We ask for another one, and we keep both |
| Who can see what the product costs us? | Nobody outside. Not in the list, not in the page |
| Can the model create new categories? | No. The website has the seven of always |
| In which language? | In the one of the supplier's text |

## Requirements

| ID | Requirement | How it's checked |
| --- | --- | --- |
| R1 | When a person sends a valid product, the API shall save it and answer `201` with its `id` | `test_products.py` |
| R2 | If the data isn't valid, then the API shall answer `422` and save nothing | `test_products.py` |
| R3 | The API shall never return `supplier_cost` | `test_products.py`, and the documentation at `/docs` |
| R4 | When a person asks for one product, the API shall return it with all its suggestions | `test_products.py` and `test_enrich.py` |
| R5 | If a product doesn't exist, then the API shall answer `404` without calling the model | `test_enrich.py` |
| R6 | When a person asks for a suggestion, the API shall make one call to the model, save the result with its own `id` and `product_id`, and answer `201` | `test_enrich.py` |
| R7 | If the model doesn't answer in 30 seconds, or its answer isn't valid, then the API shall answer `502` and save nothing | `test_enrich.py`. The 30 seconds are in `llm.py` |
| R8 | The suggestion shall use only what the text of the supplier says | A person, in `docs/review.md` |

## Out of this version

A database, users and passwords, accepting or rejecting a suggestion, and changing or deleting products.
