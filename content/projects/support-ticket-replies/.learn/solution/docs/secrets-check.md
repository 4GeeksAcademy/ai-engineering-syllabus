# Can the agent see the key?

Tested with a fake key and the engine of Copilot (Copilot CLI 1.0.129), on Windows and on Linux.

| Way | Without protection | With protection |
| --- | ------------------ | --------------- |
| Open `.env` | It saw the key | Blocked |
| `cat .env` in the terminal | It saw the key | Blocked |
| `uv run peek.py` | It saw the key | The script ran, but the agent received `[HIDDEN]` |

**What is closed:** the three ways of the table, in Copilot.

**What is still open:** a script that changes the key before it shows it, for example by writing it backwards. The protection looks for the exact value, so it wouldn't find it. In Cursor, a script can show the key without changing it, because the protection can't hide the answer of a command.

**What we do about it:** the real key isn't in the folder while the agent works. We write it in `.env` only to run the program. If it appears in a chat, we delete it in the 4Geeks profile and create another one.
