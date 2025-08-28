
#Write a program to accept 2 numbers “m” and “n” from the user and determine m^n (without using predefined functions).
m = int(input("Enter the base number (m): "))
n = int(input("Enter the exponent number (n): "))
# Function to calculate m^n without using predefined functions
def power(base, exponent):
    result = 1
    for _ in range(exponent):
        result *= base
    return result
result = power(m, n)
print(f"{m} raised to the power of {n} is: {result}")