"""Keep the values of .env away from the agent.

The editor runs this file before and after each tool that the agent uses.
Copilot and Cursor send different data, so there is one function for each one.
"""

import json
import re
import sys
from pathlib import Path
from typing import Any

ENV_PATH = Path(__file__).parents[2] / ".env"
# .env, .env.local or .e*, but not .env.example
ENV_NAME = re.compile(r"\.env(?!\.example)(?![a-z])|\.e\w{0,2}[*?\[]", re.IGNORECASE)
# The arguments that say what a tool opens or runs, not what it writes
TARGETS = ("path", "paths", "file_path", "command", "glob")
REASON = "The agent can't use .env. Ask the person to check it."


def is_forbidden(targets: object) -> bool:
    """Return True when a path or a command names the .env file."""
    return bool(ENV_NAME.search(json.dumps(targets)))


def hide(text: str) -> str:
    """Replace each long value of .env with [HIDDEN]."""
    if not ENV_PATH.exists():
        return text
    for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
        name, _, value = line.partition("=")
        value = value.strip().strip("\"'")
        if name.strip().endswith(("KEY", "TOKEN", "SECRET", "PASSWORD")) and value:
            text = text.replace(value, "[HIDDEN]")
    return text


def answer_copilot(event: dict[str, Any]) -> dict[str, Any]:
    """Block a tool before it runs, or hide the values in its result."""
    if "toolResult" in event:
        result = event["toolResult"]
        text = result.get("textResultForLlm", "")
        if hide(text) == text:
            return {}
        return {"modifiedResult": {**result, "textResultForLlm": hide(text)}}
    arguments = event.get("toolArgs")
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except ValueError:
            return {}
    targets = [arguments.get(name) for name in TARGETS] if arguments else []
    if is_forbidden(targets):
        return {"permissionDecision": "deny", "permissionDecisionReason": REASON}
    return {}


def answer_cursor(event: dict[str, Any]) -> dict[str, Any]:
    """Allow or deny. Cursor can't hide the result of a command."""
    if is_forbidden([event.get("file_path"), event.get("command")]):
        return {"permission": "deny", "user_message": REASON, "agent_message": REASON}
    return {"permission": "allow"}


def main() -> None:
    """Read the event and write the answer, both in JSON."""
    event = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    answer = answer_cursor if "hook_event_name" in event else answer_copilot
    print(json.dumps(answer(event)))


if __name__ == "__main__":
    main()
