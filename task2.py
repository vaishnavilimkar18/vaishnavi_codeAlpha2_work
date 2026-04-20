# Hardcoded stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_investment = 0

n = int(input("How many stocks you want to enter? "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        total = stocks[name] * qty
        total_investment += total
    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total_investment)

# Save result into file
file = open("investment.txt", "w")
file.write(f"Total Investment Value = {total_investment}")
file.close()

print("Result saved in investment.txt")