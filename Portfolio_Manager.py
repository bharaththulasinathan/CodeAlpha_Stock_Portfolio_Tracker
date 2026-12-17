# Stock Portfolio Tracker
stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "WIPRO": 500,
    "RELIANCE": 2800,
    "HCL": 1600
}
portfolio = {}
def add_stock():
    stock = input("Enter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            print("Stock added successfully!")
        else:
            print("Quantity must be positive.")
    else:
        print("Stock not available!")
def view_portfolio():
    if not portfolio:
        print("Your portfolio is empty.")
        return
    total = 0
    print("\n----- STOCK PORTFOLIO -----")
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total += value
        print(stock, "| Quantity:", quantity,
              "| Price:", price, "| Value:", value)
    print("---------------------------")
    print("Total Investment:", total)

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. View Available Stocks")
    print("2. Add Stock")
    print("3. View Portfolio")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\nAvailable Stocks:")
        for stock, price in stock_prices.items():
            print(stock, ":", price)
    elif choice == "2":
        add_stock()
    elif choice == "3":
        view_portfolio()
    elif choice == "4":
        print("Thank you for using Stock Portfolio Tracker!")
        break
    else:
        print("Invalid choice! Try again.")
