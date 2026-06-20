stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 140
}

portfolio = []
total_investment = 0

print("=" * 45)
print("📈 STOCK PORTFOLIO TRACKER")
print("=" * 45)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} = ${price}")

while True:
    stock_name = input("\nEnter stock name or type 'done' to finish: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available. Please choose from the list.")
        continue

    quantity = input("Enter quantity: ")

    if not quantity.isdigit():
        print("❌ Please enter a valid number.")
        continue

    quantity = int(quantity)
    investment = stock_prices[stock_name] * quantity
    total_investment += investment

    portfolio.append([stock_name, stock_prices[stock_name], quantity, investment])

    print(f"✅ {stock_name}: {quantity} shares × ${stock_prices[stock_name]} = ${investment}")

print("\n" + "=" * 45)
print("📊 PORTFOLIO SUMMARY")
print("=" * 45)

for item in portfolio:
    print(f"{item[0]} | Price: ${item[1]} | Quantity: {item[2]} | Investment: ${item[3]}")

print("-" * 45)
print(f"💰 Total Investment Value = ${total_investment}")

with open("portfolio_summary.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 30 + "\n")

    for item in portfolio:
        file.write(f"{item[0]} | Price: ${item[1]} | Quantity: {item[2]} | Investment: ${item[3]}\n")

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value = ${total_investment}\n")

print("\n📁 Result saved successfully in portfolio_summary.txt")