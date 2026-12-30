# Spec: the drafts in a spreadsheet

> Written with the skill `write-spec`, from Raquel's message. Nothing is built yet.

## Goal

A person from the support team opens the drafts in Excel and knows which ones to begin with.

## Decisions

| What wasn't clear in the request | What was decided | By |
| -------------------------------- | ---------------- | --- |
| "The ticket": its number or its text? | The number. The team has the text in its own program | Raquel |
| The order of the rows | First the ones that need a person, and then the drafts by priority | Raquel |
| A ticket without a draft | It has a row with the reason, and the cell of the draft is empty | Raquel |
| "What is missing", when there are several things | One cell, separated by commas | Raquel |
| When the file is made | Each time that the drafts are written. It replaces the one before | Raquel |
| "It has to look good" | It opens in Excel with two clicks, and "teléfono" and "não" can be read | Raquel |
| `output/drafts.json` | It stays: it's R9 of the reply drafts | The developer |

This order isn't the one on the screen. R7 of `docs/reply-drafts/spec.md` puts the tickets without a triage at the end, and it doesn't change.

## Requirements

| ID | Requirement | How it's checked | Status |
| --- | --- | --- | --- |
| X1 | When the program saves the drafts, it shall also write `output/drafts.csv`, and replace the file of before | Test | Pending |
| X2 | The file shall have one row for each ticket, with these columns: ticket, priority, draft, missing, reason | Test | Pending |
| X3 | The file shall have first the tickets that need a person, and then the drafts in the order `HIGH`, `MEDIUM`, `LOW` | Test | Pending |
| X4 | If a ticket has no draft, then the program shall leave the cell of the draft empty and write the reason | Test | Pending |
| X5 | When a draft needs several pieces of information, the program shall write them in one cell, separated by commas | Test | Pending |
| X6 | The file shall show "teléfono" and "não" correctly when it's opened in Excel with two clicks | A person, in Excel | Pending |
| X7 | If the file can't be written, then the program shall say it and keep `output/drafts.json` | Test | Pending |

## Out of this version

The text of the ticket, sending the file, and reading the changes that the team makes in it.
