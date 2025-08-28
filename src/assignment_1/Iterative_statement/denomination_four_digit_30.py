#Write a program to accept a four digit number from the user and display its denomination.

number = input("Enter a four-digit number: ")
# Function to display the denomination of a four-digit number
def display_denomination(num):
    if len(num) != 4 or not num.isdigit():
        print("Please enter a valid four-digit number.")
        return
    denominations = [1000, 100, 10, 1]
    for i, digit in enumerate(num):
        value = int(digit) * denominations[i]
        print(f"{digit} * {denominations[i]} = {value}")
display_denomination(number)