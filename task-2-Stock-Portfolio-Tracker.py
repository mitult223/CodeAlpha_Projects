
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

n = int(input("\nHow many different stocks do you want to buy? "))

for i in range(n):
    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print("Investment in", stock, "=", "$", investment)

    else:
        print("Stock not available!")

print("\n----- YOUR PORTFOLIO -----")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "| Quantity:", quantity, "| Value: $", value)

print("\nTotal Investment: $", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")
