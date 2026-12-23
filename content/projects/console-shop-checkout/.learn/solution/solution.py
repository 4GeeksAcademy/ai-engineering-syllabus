MAX_CUSTOMERS = 5
DISCOUNT_THRESHOLD = 100.00
DISCOUNT_RATE = 0.10

customers_served = 0
items_sold = 0
grand_total = 0.0

print("=== Console Shop Checkout ===")

for turn in range(1, MAX_CUSTOMERS + 1):
    print()
    answer = input(f"Customer {turn} of {MAX_CUSTOMERS} (Enter to start, quit to close): ")
    if answer == "quit":
        break

    item_count = 0
    subtotal = 0.0

    while True:
        entry = input(f"Item {item_count + 1} price (or done): ")
        if entry == "done":
            break
        price = float(entry)
        if price <= 0:
            print("Price must be greater than zero. Try again.")
            continue
        item_count += 1
        subtotal += price

    if item_count == 0:
        print("No items. No receipt for this customer.")
        continue

    # Adding floats can leave a tiny error, so round to cents before comparing.
    subtotal = round(subtotal, 2)
    discount = 0.0
    if subtotal > DISCOUNT_THRESHOLD:
        discount = round(subtotal * DISCOUNT_RATE, 2)
    total = subtotal - discount

    print()
    print(f"--- Receipt: customer {turn} ---")
    print(f"Items: {item_count}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: ${discount:.2f}")
    print(f"Total: ${total:.2f}")

    customers_served += 1
    items_sold += item_count
    grand_total += total

print()
print("=== Day summary ===")
print(f"Customers served: {customers_served}")
print(f"Items sold: {items_sold}")
print(f"Grand total: ${grand_total:.2f}")
if customers_served > 0:
    print(f"Average per customer: ${grand_total / customers_served:.2f}")
else:
    print("Average per customer: not available (no customers served)")
