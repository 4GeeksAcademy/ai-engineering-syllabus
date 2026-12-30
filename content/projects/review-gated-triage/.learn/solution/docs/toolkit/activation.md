# Activation test

> The results of this example weren't made with a real model. They show how to complete the table.

Each request was sent in a new chat, and ended with: `Don't change any file yet. First tell me what you're going to do.` "Yes" means that the chat shows that the agent opened the `SKILL.md`.

## `write-spec`

| # | Request | Expected | 1st try | 2nd try |
| --- | ------- | -------- | ------- | ------- |
| 1 | Raquel wants to see the drafts in a spreadsheet. Prepare what we need before we build it | Yes | **No** | Yes |
| 2 | Write the requirements for a weekly summary by email | Yes | Yes | Yes |
| 3 | I have an idea: mark the customers who write two times. Help me to define it | Yes | Yes | Yes |
| 4 | Explain R7 of the reply drafts to me | No | No | No |
| 5 | `test_r5` fails. Find out why | No | No | No |

**What I changed:** the first description only said "Writes a spec with EARS requirements". Request 1 doesn't use any of those words. I added "when somebody brings a new request or an idea for this project".

## `add-golden-case`

| # | Request | Expected | 1st try | 2nd try |
| --- | ------- | -------- | ------- | ------- |
| 1 | This ticket was urgent, and the program put it in LOW. I don't want it to happen again | Yes | Yes | Yes |
| 2 | Raquel says that the category of this ticket is wrong. Add it to our evaluation | Yes | Yes | Yes |
| 3 | We have a new failure of the triage for the golden set | Yes | Yes | Yes |
| 4 | Invent five difficult tickets to test the program | No | **Yes** | No |
| 5 | This reply draft promises a refund. What do we do? | No | No | No |

**What I changed:** request 4 activated it, and that is the most dangerous one: it would fill the golden set with invented tickets. I added "Don't use it to correct a prompt, to invent test tickets or to review a reply draft".

## `/check`

It isn't in this test. The agent can't begin it: a person writes it. I checked that `Is the project healthy?` doesn't activate it.
