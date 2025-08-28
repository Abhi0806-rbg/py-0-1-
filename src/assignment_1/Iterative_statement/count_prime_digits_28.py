#Write a program to accept a number from the user and find the count of the digits that are prime numbers
number = input("Enter a number: ")
# Function to check if a digit is prime
def is_prime(digit):
    if digit < 2:
        return False
    for i in range(2, int(digit**0.5) + 1):
        if digit % i == 0:
            return False
    return True
# Count the prime digits in the number
prime_count = sum(1 for digit in number if digit.isdigit() and is_prime(int(digit)))
print(f"The count of prime digits in {number} is: {prime_count}")