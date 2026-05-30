# ==============================
# STOCK PORTFOLIO TRACKER
# CodeAlpha Internship Project
# ==============================

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 320,
    "AMZN": 200,
    "NVDA": 450
}

portfolio = {}

print("=" * 50)
print("📈 WELCOME TO STOCK PORTFOLIO TRACKER")
print("=" * 50)

while True:

    print("\nAvailable Stocks:")
    for stock, price in stocks.items():
        print(f"{stock} : ₹{price}")

    stock_name = input(
        "\nEnter stock symbol (or type DONE to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("❌ Invalid stock symbol.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

        print("✅ Stock added successfully!")

    except ValueError:
        print("❌ Please enter a valid number.")

# Portfolio Summary

print("\n" + "=" * 50)
print("📊 PORTFOLIO SUMMARY")
print("=" * 50)

total_investment = 0
highest_stock = ""
highest_value = 0

if len(portfolio) == 0:
    print("No stocks were added.")

else:

    print(
        f"{'Stock':<10}{'Price':<10}{'Qty':<10}{'Investment':<15}"
    )

    print("-" * 50)

    for stock, qty in portfolio.items():

        price = stocks[stock]
        investment = price * qty

        total_investment += investment

        if investment > highest_value:
            highest_value = investment
            highest_stock = stock

        print(
            f"{stock:<10}₹{price:<9}{qty:<10}₹{investment:<15}"
        )

    print("-" * 50)

    print(f"\n💰 Total Investment Value : ₹{total_investment}")
    print(
        f"🏆 Highest Investment Stock : {highest_stock} (₹{highest_value})"
    )

print("\nThank you for using Stock Portfolio Tracker! 🚀")