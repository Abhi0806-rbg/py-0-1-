#Write a program to accept the bill amount and age of the customer; if the customer’s age is >50 years then give a discount of 5% on the bill.
bill_amount = float(input("Enter the bill amount: ₹"))
age = int(input("Enter the customer's age: "))

# Check if age is greater than 50 and apply discount
if age > 50:
    discount = 0.05 * bill_amount
    final_amount = bill_amount - discount
    print(f"Discount of 5% applied: ₹{discount:.2f}")
else:
    final_amount = bill_amount
    print("No discount applied.")

# final bill amount
print(f"Final bill amount: ₹{final_amount:.2f}")
