from rich.console import Console
from rich.table import Table

from pricing import cost_difference, daily_cost, monthly_cost


def format_money(amount, decimals=2):
    return f"${amount:,.{decimals}f}"


def add_cost_row(table, label, cost_a, cost_b, decimals=2):
    difference = cost_difference(cost_a, cost_b)
    table.add_row(label, format_money(cost_a, decimals), format_money(cost_b, decimals), format_money(difference, decimals))


def show_costs(call_a, call_b, calls_per_day):
    table = Table(title="LLM cost estimate")
    table.add_column("Cost")
    table.add_column("Model A", justify="right")
    table.add_column("Model B", justify="right")
    table.add_column("Difference", justify="right")
    add_cost_row(table, "Per call", call_a, call_b, decimals=6)
    add_cost_row(table, "Per day", daily_cost(call_a, calls_per_day), daily_cost(call_b, calls_per_day))
    add_cost_row(table, "Per month", monthly_cost(call_a, calls_per_day), monthly_cost(call_b, calls_per_day))
    Console().print(table)
