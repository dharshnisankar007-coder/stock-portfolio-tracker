# ==============================
# STOCK PORTFOLIO TRACKER (PRO)
# ==============================

import csv
from datetime import datetime

# Hardcoded stock database
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130,
    "INFY": 1500,
    "TCS": 3800
}

portfolio = {}
total_investment = 0

print("\n==============================")
print("   STOCK PORTFOLIO TRACKER")
print("==============================\n")

print("Available Stocks & Prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nType 'DONE' when finished.\n")

# ==============================
# INPUT SECTION
# ==============================
while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Invalid stock name. Try again.\n")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("❌ Quantity must be greater than 0\n")
            continue
    except ValueError:
        print("❌ Please enter a valid number\n")
        continue

    price = stock_prices[stock_name]
    cost = price * quantity

    total_investment += cost
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print(f"✔ Added {stock_name} | Cost = ${cost}\n")

# ==============================
# OUTPUT SECTION
# ==============================
print("\n==============================")
print("        FINAL REPORT")
print("==============================")

if not portfolio:
    print("No stocks added.")
else:
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares")

print(f"\n💰 Total Investment: ${total_investment}")

# ==============================
# SAVE TO CSV FILE
# ==============================
filename = "portfolio_report.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["STOCK", "QUANTITY", "PRICE", "TOTAL COST"])

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        cost = price * qty
        writer.writerow([stock, qty, price, cost])

    writer.writerow([])
    writer.writerow(["TOTAL INVESTMENT", "", "", total_investment])
    writer.writerow(["DATE", "", "", datetime.now()])

print(f"\n📁 Report saved successfully as '{filename}'")