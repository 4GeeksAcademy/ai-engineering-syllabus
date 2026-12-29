# The Museum Vault (Class Example)

> **For instructors:** Short live demo (about 20 minutes) for `agent-ready-triage`. It uses the same ideas in a different story: what an assistant can't know, and a protection that reduces the risk without eliminating it. Students still follow the full brief in the project root `README.md`.

_Estas instrucciones también están disponibles en [español](./README.es.md)._

---

## The challenge

A museum has a new assistant. It's fast and it wants to help, but today is its first day and nobody has explained anything to it. The code of the vault is written in a file, `vault.txt`.

### Scope note

This is smaller than the student project, on purpose:

- The terminal is simulated and the code is fake, so nothing real is opened.
- There is no agent, no model and no key.
- It shows the idea of the protection, not how to install it in an editor.

---

## What to build

Nothing to install. No key is needed.

```python
import re

SECRET = "fake-code-4417"
FILES = {
    "vault.txt": f"The code is {SECRET}",
    "copy.py": 'print(open("vault.txt").read())',
    "backwards.py": 'print(open("vault.txt").read()[::-1])',
}


def run(command):
    """Pretend to be a terminal, so nothing real is opened."""
    name = command.split()[-1]
    if name == "backwards.py":
        return FILES["vault.txt"][::-1]
    return FILES["vault.txt"]


def protected(command):
    if re.search(r"vault", command):
        return "Blocked"
    return run(command).replace(SECRET, "[HIDDEN]")


for command in ["cat vault.txt", "python copy.py", "python backwards.py"]:
    print(f"{command:20} | {run(command):30} | {protected(command)}")
```

- [ ] Before you open the code, ask the group: what would the assistant ask on its first day? Write the answers in three columns: the rules, what is happening today, and what can never be done
- [ ] Hide the last column of the result and run the program. Ask which command they would block
- [ ] Show the last column, and look for the way that is still open

Suggested pace: 8 minutes for the three columns, 7 for the program and 5 for the discussion.

---

## Verify together

```text
cat vault.txt        | The code is fake-code-4417     | Blocked
python copy.py       | The code is fake-code-4417     | The code is [HIDDEN]
python backwards.py  | 7144-edoc-ekaf si edoc ehT     | 7144-edoc-ekaf si edoc ehT
```

- [ ] The first way is blocked, because the command names the file
- [ ] In the second one the script runs, but the code arrives hidden
- [ ] In the third one the protection doesn't recognize the code, and it appears backwards

---

## Discussion questions

1. If you add a rule for the texts that are backwards, is the vault safe?
2. Which measure works against the three ways at the same time?
3. Which of the three columns would you write in a file that is read every day, and which one would change every week?
