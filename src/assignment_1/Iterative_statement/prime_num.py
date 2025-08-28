#Write a program to accept 2 different numbers from the user and print the prime numbers between these 2 numbers.
# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Ensure num1 is smaller than num2 for the range
Lb = min(num1, num2) + 1
Ub = max(num1, num2)

print(f"Prime numbers between {num1} and {num2}:")

# Loop through the range and print prime numbers
found_prime = False
for number in range(Lb,Ub):
    if is_prime(number):
        print(number, end=" ")
        found_prime = True

if not found_prime:
    print("No prime numbers found in the given range.")
else:
    print()  # For newline after printing primes
