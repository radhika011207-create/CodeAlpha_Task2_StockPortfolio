stock_prices = {
    "AAPL": 180,
    "GOOGL": 140,
    "MSFT": 420,
    "TSLA": 250,
    "AMZN": 190
}

portfolio = {}


def show_stocks():
    print("\n📈 Available Stocks")
    print("-" * 35)

    for stock, price in stock_prices.items():
        print(f"{stock:<10} ${price:.2f}")

    print("-" * 35)


def add_stock():
    show_stocks()

    stock = input("Enter stock symbol: ").upper().strip()

    if stock not in stock_prices:
        print("❌ Stock not available.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            return

    except ValueError:
        print("❌ Please enter a valid whole number.")
        return

    price = stock_prices[stock]

    if stock in portfolio:
        portfolio[stock]["quantity"] += quantity
        print(f"✅ {stock} quantity updated successfully.")

    else:
        portfolio[stock] = {
            "quantity": quantity,
            "price": price
        }

        print(f"✅ {quantity} shares of {stock} added successfully.")


def show_portfolio():

    if not portfolio:
        print("\n📭 Your portfolio is empty.")
        return

    print("\n" + "=" * 65)
    print("                 📊 PORTFOLIO SUMMARY")
    print("=" * 65)

    print(
        f"{'Stock':<10}"
        f"{'Quantity':<12}"
        f"{'Price':<12}"
        f"{'Investment':<15}"
    )

    print("-" * 65)

    total_investment = 0

    for stock, details in portfolio.items():

        quantity = details["quantity"]
        price = details["price"]

        investment = quantity * price
        total_investment += investment

        print(
            f"{stock:<10}"
            f"{quantity:<12}"
            f"${price:<11.2f}"
            f"${investment:<14.2f}"
        )

    print("-" * 65)
    print(f"💰 Total Investment: ${total_investment:.2f}")
    print("=" * 65)


def save_report():

    if not portfolio:
        print("\n📭 Your portfolio is empty. Nothing to save.")
        return

    total_investment = 0

    with open("portfolio_report.txt", "w") as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 50 + "\n\n")

        for stock, details in portfolio.items():

            quantity = details["quantity"]
            price = details["price"]
            investment = quantity * price

            total_investment += investment

            file.write(f"Stock: {stock}\n")
            file.write(f"Quantity: {quantity}\n")
            file.write(f"Price per Share: ${price:.2f}\n")
            file.write(f"Investment: ${investment:.2f}\n")
            file.write("-" * 40 + "\n")

        file.write("\nTOTAL INVESTMENT\n")
        file.write("=" * 40 + "\n")
        file.write(f"${total_investment:.2f}\n")

    print("\n✅ Portfolio report saved successfully!")
    print("📄 File: portfolio_report.txt")


while True:

    print("\n" + "=" * 45)
    print("        📈 STOCK PORTFOLIO TRACKER")
    print("=" * 45)

    print("1️⃣  View Available Stocks")
    print("2️⃣  Add Stock to Portfolio")
    print("3️⃣  View Portfolio")
    print("4️⃣  Save Portfolio Report")
    print("5️⃣  Exit")

    choice = input("\n👉 Enter your choice (1-5): ").strip()

    if choice == "1":
        show_stocks()

    elif choice == "2":
        add_stock()

    elif choice == "3":
        show_portfolio()

    elif choice == "4":
        save_report()

    elif choice == "5":
        print("\n👋 Thank you for using Stock Portfolio Tracker!")
        print("🚀 Keep learning and keep coding!")
        break

    else:
        print("❌ Invalid choice. Please select a number from 1 to 5.")
        