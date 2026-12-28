"""Lab 1: count tokens on this computer and compare them with the service."""

import tiktoken

from llm import ask

TEXTS = {
    "English": "The order arrived two days late and the box was open.",
    "Spanish": "El pedido llegó dos días tarde y la caja estaba abierta.",
    "Code": "for order in orders: print(order['id'], order['total'])",
    "Emojis": "📦😡 2 days late!!! 😭😭",
}

encoding = tiktoken.get_encoding("o200k_base")

print("Text    | Characters | Words | Tokens")
for name, text in TEXTS.items():
    words = len(text.split())
    tokens = len(encoding.encode(text))
    print(f"{name:<7} | {len(text):>10} | {words:>5} | {tokens:>6}")

for name in ("English", "Spanish"):
    prompt = f"Answer only with the word ok. {TEXTS[name]}"
    reply = ask(prompt, lab="1")
    here = len(encoding.encode(prompt))
    print(f"{name}: {here} here, {reply.input_tokens} in the service")
