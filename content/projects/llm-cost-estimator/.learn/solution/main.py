from display import show_costs
from pricing import cost_per_call


def ask_whole_number(question):
    number = int(input(question))
    while number < 0:
        print("The number cannot be negative. Try again.")
        number = int(input(question))
    return number


def ask_price(question):
    price = float(input(question))
    while price < 0:
        print("The number cannot be negative. Try again.")
        price = float(input(question))
    return price


print("=== LLM Cost Estimator ===")
print()
input_tokens = ask_whole_number("Input tokens per call: ")
output_tokens = ask_whole_number("Output tokens per call: ")
calls_per_day = ask_whole_number("Calls per day: ")
print()
print("Prices in dollars per 1 million tokens")
input_price_a = ask_price("Model A, input price: ")
output_price_a = ask_price("Model A, output price: ")
input_price_b = ask_price("Model B, input price: ")
output_price_b = ask_price("Model B, output price: ")
print()
call_a = cost_per_call(input_tokens, output_tokens, input_price_a, output_price_a)
call_b = cost_per_call(input_tokens, output_tokens, input_price_b, output_price_b)
show_costs(call_a, call_b, calls_per_day)
