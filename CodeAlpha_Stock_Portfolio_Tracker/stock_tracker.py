# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input(
        "\nEnter stock name (or 'done' to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Price:", price)
        print("Quantity:", quantity)
        print("Investment:", investment)

    else:
        print("Stock not found!")

print("\nTotal Investment:", total_investment)
print("Thank you for using Stock Portfolio Tracker!")