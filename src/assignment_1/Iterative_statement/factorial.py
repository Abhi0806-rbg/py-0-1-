#Write a program to accept a number and find the factorial of the number.
num = int(input("Enter a non-negative integer: "))

# Factorial is not defined for negative numbers
if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
    print(f"The factorial of {num} is: {factorial}")
