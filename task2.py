# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_value = 0

print("📈 Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not found!")
        continue

    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = quantity

# Calculate total investment
print("\n📊 Portfolio Summary")
print("-" * 30)

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_value += value
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print("-" * 30)
print(f"💰 Total Investment Value: ${total_value}")

# Save to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("-" * 30 + "\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n"
        )

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value: ${total_value}")

print("\n✅ Portfolio summary saved to 'portfolio_summary.txt'")