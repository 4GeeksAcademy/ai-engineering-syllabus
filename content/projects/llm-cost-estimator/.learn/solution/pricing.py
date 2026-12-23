TOKENS_PER_PRICE = 1_000_000
DAYS_PER_MONTH = 30


def cost_of_tokens(tokens, price_per_million):
    return tokens * price_per_million / TOKENS_PER_PRICE


def cost_per_call(input_tokens, output_tokens, input_price, output_price):
    return cost_of_tokens(input_tokens, input_price) + cost_of_tokens(output_tokens, output_price)


def daily_cost(cost_of_one_call, calls_per_day):
    return cost_of_one_call * calls_per_day


def monthly_cost(cost_of_one_call, calls_per_day):
    return daily_cost(cost_of_one_call, calls_per_day) * DAYS_PER_MONTH


def cost_difference(cost_a, cost_b):
    if cost_a > cost_b:
        return cost_a - cost_b
    return cost_b - cost_a
