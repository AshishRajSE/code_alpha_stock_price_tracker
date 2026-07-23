stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

print("----Stock Price Tracker----")

total_investment = 0
purchase = {}

while True:

    stk = input('Enter the stock name that you want (or Enter Done): ').upper()
    
    if stk == "DONE":
        print("Thank you for using our Tool.")
        break

    if stk not in stock_prices:
        print("Stock not available!")
        continue

    while True:
        qty_val = input("Enter number of quantity: ")
        if qty_val.isdigit():
            qty = int(qty_val)
            break
        else:
            print("Invalid quantity. Enter correct digit..")
    
    value = stock_prices[stk] * qty
    print(f"{stock_prices[stk]} * {qty} = {value}")

    if stk in purchase:
        purchase[stk] += qty
    else:
        purchase[stk] = qty


print("\n----- Portfolio Summary -----")

for stk, qty in purchase.items():
    investment = stock_prices[stk] * qty
    total_investment += investment
    print(f"{stk}: {qty} shares x ${stock_prices[stk]} = ${investment}")

print(f"\nTotal Investment = ${total_investment}")



# Save result to a text file
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary\n")
        file.write("-----------------\n")

        for stock, quantity in purchase.items():
            investment = stock_prices[stock] * quantity
            file.write(f"{stock}: {quantity} shares x ${stock_prices[stock]} = ${investment}\n")

        file.write(f"\nTotal Investment = ${total_investment}")

    print("Portfolio saved successfully in portfolio.txt")