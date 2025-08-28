# Write a program to accept a number from the user. If the number is negative then convert it to a positive number and print; if it is a positive number, print it as is.
num = float(input("Enter a number: "))

# Check if the number is negative
if num < 0:
    num = -num  # Convert to positive


print(f"The positive value is: {num}")
