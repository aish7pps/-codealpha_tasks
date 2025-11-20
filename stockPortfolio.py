
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3400
}


portfolio = {}


while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print(f"{stock} price not found! Available stocks: {list(stock_prices.keys())}")
        continue
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + quantity


total_investment = 0
print("\nYour Stock Portfolio:")
print("---------------------")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(f"{stock}: {quantity} shares x ${price} = ${investment}")

print("---------------------")
print(f"Total Investment: ${total_investment}")


save = input("\nDo you want to save the result to a file? (y/n): ").lower()
if save == 'y':
    filename = "stock_portfolio.txt"
    with open(filename, "w") as f:
        f.write("Your Stock Portfolio:\n")
        f.write("---------------------\n")
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            f.write(f"{stock}: {quantity} shares x ${price} = ${investment}\n")
        f.write("---------------------\n")
        f.write(f"Total Investment: ${total_investment}\n")
    print(f"Portfolio saved to {filename}")
