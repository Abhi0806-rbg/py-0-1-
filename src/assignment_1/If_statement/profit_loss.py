#If cost price and selling price of an item is input through the keyboard, write a program to determine whether the seller has made a profit or incurred a loss. Also determine the quantum of profit or loss.
cost_price = float(input("Enter the cost price (₹): "))
selling_price = float(input("Enter the selling price (₹): "))

# Determine profit, loss, or no profit/loss
if selling_price > cost_price:
    profit = selling_price - cost_price
    print(f"Profit of ₹{profit:.2f}")
elif cost_price > selling_price:
    loss = cost_price - selling_price
    print(f"Loss of ₹{loss:.2f}")