---
name: write-spec
description: Turns a request into a spec with EARS requirements, before there is any code. Use it when somebody brings a new request or an idea for this project, or asks for its spec or its requirements. Don't use it to write code, to fix a bug or to explain a spec that already exists.
---

# Write a spec

Leave one spec that another person can build without asking anything.

## Inputs

- The request, with the words of the person who wrote it: from the chat. If you only have a summary, ask for the original.
- The name of the folder, such as `reply-drafts`: from the chat. If it's missing, propose one and ask.
- The format: from `docs/reply-drafts/spec.md`. Copy its sections, not its content.
- What already exists: from `memory-bank/product.md`, `memory-bank/status.md` and the specs of `docs/`.

## Steps

1. Read the inputs. Don't write any file yet.
2. Look for what two people could understand in a different way: words without a number, cases that nobody mentions, and contradictions with another spec.
3. Ask the person at most 7 questions, all together, with the most important ones first. **Stop and wait for the answers.**
4. Write between 4 and 12 requirements in EARS, each one with an ID, one `shall` and how it's checked: with a test or by a person.
5. Write the decisions. Next to each one, say who made it: the person who asked, or the person who is in this chat.
6. Write what stays out.

## Output

One file, `docs/<name>/spec.md`, with these sections: Goal, Decisions, Requirements and Out of this version. All the requirements begin as `Pending`.

## Acceptance criteria

- Each requirement has one `shall`, and says how it's checked.
- There are no words such as "fast", "easy" or "good" without a number or an example.
- Each answer of the person is in the decisions or in a requirement.
- Nothing contradicts another spec. If something changes one, the decisions say which requirement.

## If something goes wrong

- If the person doesn't know an answer, write it in the decisions as `Not decided`, with their name. Don't choose for them.
- If the file already exists, show what would change and ask before you write.
- If they ask you for the code too, finish the spec and stop. The code is another task.
