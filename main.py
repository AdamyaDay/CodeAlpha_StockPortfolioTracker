stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420
}

total = 0

while True:

    stock_name = input("Enter stock name (or type done to exit): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available")
        continue

    quantity = int(input("Enter quantity: "))

    value = stock_prices[stock_name] * quantity
    total += value

print("\nTotal Investment Value =", total)