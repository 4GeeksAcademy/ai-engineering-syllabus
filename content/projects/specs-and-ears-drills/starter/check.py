"""Check the form of the drills: uv run check.py.

It only looks at the form. It can't know if a requirement is a good idea.
"""

import re
import sys
from collections import Counter
from pathlib import Path

DRILLS_FOLDER = Path(__file__).parent / "drills"

# How each pattern starts, in English and in Spanish
PATTERNS = {
    "always": r"(The|Each|No|El|La|Los|Las|Cada|Ningún|Ninguna) ",
    "event": r"(When|Cuando) .+, ",
    "state": r"(While|Mientras) .+, ",
    "unwanted": r"(If .+, then|Si .+, entonces) ",
    "optional": r"(Where|Donde) .+, ",
}
PATTERN_NAMES = {
    "siempre": "always",
    "evento": "event",
    "estado": "state",
    "no deseado": "unwanted",
    "opcional": "optional",
}
OBLIGATION = re.compile(r"\b(shall|debe|deben)\b", re.IGNORECASE)
VAGUE = re.compile(
    r"\b(fast|quick|quickly|easy|easily|simple|nice|good|better|soon|often|many|few"
    r"|some|several|properly|correctly|appropriate|should|could|as possible|etc"
    r"|rápido|rápida|rápidamente|fácil|fácilmente|sencillo|sencilla|bonito|bonita"
    r"|bueno|buena|bien|mejor|pronto|a menudo|muchos|muchas|pocos|pocas|algunos"
    r"|algunas|varios|varias|correctamente|adecuado|adecuada|debería|deberían"
    r"|podría|posible)\b",
    re.IGNORECASE,
)
REQUIREMENT = re.compile(r"^- \*\*(R\d+)\*\* \(([^)]*)\):(.*)$", re.MULTILINE)
TASK = re.compile(r"^- \[([ x])\] \*\*(T\d+)\*\* \(([^)]*)\):(.*)$", re.MULTILINE)
CHECK = re.compile(r"(Check|Comprobación):(.*)$")


def read(name: str) -> str:
    """Read one drill."""
    return (DRILLS_FOLDER / name).read_text(encoding="utf-8")


def rows(text: str) -> list[list[str]]:
    """Return the rows of the tables that start with a number."""
    lines = [line for line in text.splitlines() if re.match(r"\| \d+ \|", line)]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines]


def repeated_ids(names: list[str]) -> list[str]:
    """Return a problem for each ID that appears more than once."""
    return [
        f"{n}: the ID is repeated" for n, times in Counter(names).items() if times > 1
    ]


def pattern_name(written: str) -> str:
    """Return the name of a pattern in English."""
    written = written.strip().lower()
    return PATTERN_NAMES.get(written, written)


def check_requirement(name: str, pattern: str, text: str) -> list[str]:
    """Return the problems of form of one requirement."""
    text = text.strip()
    if not text:
        return [f"{name}: it's empty"]
    pattern = pattern_name(pattern)
    if pattern not in PATTERNS:
        return [f"{name}: write its pattern between the parentheses"]
    problems = []
    if not re.match(PATTERNS[pattern], text):
        problems.append(f"{name}: it doesn't start like the pattern '{pattern}'")
    if len(OBLIGATION.findall(text)) != 1:
        problems.append(f"{name}: it needs 'shall' (or 'debe') exactly once")
    for word in VAGUE.findall(text):
        problems.append(f"{name}: '{word}' is vague. What do you measure?")
    return problems


def check_spec(text: str) -> list[str]:
    """Check all the requirements and their IDs."""
    found = REQUIREMENT.findall(text)
    problems = [p for row in found for p in check_requirement(*row)]
    return problems + repeated_ids([name for name, _, _ in found])


def check_tasks(text: str) -> list[str]:
    """Check that each task has a requirement that exists and a way to check it."""
    requirements = {name for name, _, _ in REQUIREMENT.findall(text)}
    tasks = TASK.findall(text)
    problems = []
    covered = set()
    for _, name, cited, rest in tasks:
        ids = re.findall(r"R\d+", cited)
        covered.update(ids)
        if not ids:
            problems.append(f"{name}: it doesn't cite any requirement")
        for missing in [i for i in ids if i not in requirements]:
            problems.append(f"{name}: {missing} doesn't exist")
        check = CHECK.search(rest)
        if check is None or not check.group(2).strip():
            problems.append(f"{name}: write how to check it")
    problems += repeated_ids([name for _, name, _, _ in tasks])
    problems += [f"{n}: no task covers it" for n in sorted(requirements - covered)]
    return problems


def drill_1() -> list[str]:
    """Check ten requirements, two of each pattern."""
    text = read("1-ears.md")
    found = REQUIREMENT.findall(text)
    problems = check_spec(text)
    names = [pattern_name(pattern) for _, pattern, _ in found]
    if len(found) != 10 or any(names.count(pattern) != 2 for pattern in PATTERNS):
        problems.append("There must be 10 requirements, 2 of each pattern")
    return problems


def drill_2() -> list[str]:
    """Check the scope: one decision for each idea, and 4 musts at most."""
    problems = []
    musts = 0
    for number, _, decision, reason in rows(read("2-scope.md")):
        decision = decision.lower().replace("’", "'")
        musts += decision == "must"
        if decision not in ("must", "could", "won't"):
            problems.append(f"Idea {number}: write must, could or won't")
        if not reason:
            problems.append(f"Idea {number}: the reason is missing")
    if musts > 4:
        problems.append(f"There are {musts} musts, and 4 is the maximum")
    return problems


def drill_3() -> list[str]:
    """Check the classification and the tasks."""
    text = read("3-spec-plan-tasks.md")
    problems = [
        f"Sentence {number}: write spec, plan or task"
        for number, _, answer in rows(text)
        if answer.lower() not in ("spec", "plan", "task", "tarea")
    ]
    if len(TASK.findall(text)) < 3:
        problems.append("Write at least 3 tasks")
    return problems + check_spec(text) + check_tasks(text)


def drill_4() -> list[str]:
    """Check the spec after the change, and that there is something to redo."""
    text = read("4-change.md")
    problems = check_spec(text) + check_tasks(text)
    if all(done == "x" for done, *_ in TASK.findall(text)):
        problems.append("All the tasks are done. Which ones does the change affect?")
    problems += [
        f"Row {number} of the record: it's not complete"
        for number, *cells in rows(text)
        if not all(cells)
    ]
    return problems


def drill_5() -> list[str]:
    """Check that each situation has a method and a reason."""
    return [
        f"Situation {number}: write SDD, GDD or ODD, and a reason"
        for number, _, method, reason in rows(read("5-method.md"))
        if method.upper() not in ("SDD", "GDD", "ODD") or not reason
    ]


def main() -> int:
    """Check the five drills."""
    total = 0
    for number, drill in enumerate([drill_1, drill_2, drill_3, drill_4, drill_5], 1):
        try:
            problems = drill()
        except (FileNotFoundError, ValueError) as error:
            problems = [f"It can't be read. Did you change a table? ({error})"]
        total += len(problems)
        print(f"Drill {number}: {'ok' if not problems else f'{len(problems)} to fix'}")
        for problem in problems:
            print(f"  - {problem}")
    print("\nThis only checks the form. Another person has to say if it's good.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
