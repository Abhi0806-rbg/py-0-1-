#Write a program to accept a five digit number and increment each digit by one and display the number (digit 9 gets incremented to 0).

number = input("Enter a five-digit number: ")
# Function to increment each digit by one
def increment_digits(num):
    if len(num) != 5 or not num.isdigit():
        print("Please enter a valid five-digit number.")
        return
    incremented_number = ""
    for digit in num:
        incremented_digit = (int(digit) + 1) % 10  # Increment and wrap around at 9
        incremented_number += str(incremented_digit)
    print(f"Incremented number: {incremented_number}")
increment_digits(number)
