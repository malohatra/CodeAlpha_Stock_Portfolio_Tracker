stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

portfolio = {}

n = int(input("How many stocks do you want to add? "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not found!")

total_value = 0

print("\n----- Portfolio Summary -----")

for stock, qty in portfolio.items():
    price = stocks[stock]
    investment = price * qty

    print("{stock} -> {qty} shares × ${price} = ${investment}")

    total_value += investment

print("Total Portfolio Value = ${total_value}")
import csv

with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])

    for stock, qty in portfolio.items():
        price = stocks[stock]
        investment = qty * price

        writer.writerow([stock, qty, price, investment])

print("Portfolio saved to portfolio.csv")