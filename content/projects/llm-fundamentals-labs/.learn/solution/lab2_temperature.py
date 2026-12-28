"""Lab 2: the same prompt five times with each temperature."""

from llm import ask

PROMPT = (
    "Invent a name for a coffee shop that is run by cats. Answer only with the name."
)

for temperature in (0, 1):
    answers = [
        ask(PROMPT, temperature=temperature, lab="2").text.strip() for _ in range(5)
    ]
    print(f"Temperature {temperature}: {len(set(answers))} different answers")
    for answer in answers:
        print(f"- {answer}")
