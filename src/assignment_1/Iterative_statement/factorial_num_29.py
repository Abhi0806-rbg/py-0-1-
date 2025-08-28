#Write a program to accept a number and find the factorial of the number (using while loop).
number = int(input("Enter a number to find its factorial: "))
# Function to calculate factorial using a while loop
def factorial(n):
    result = 1
    while n > 1:
        result *= n
        n -= 1
    return result
fact_result = factorial(number)
print(f"The factorial of {number} is: {fact_result}")