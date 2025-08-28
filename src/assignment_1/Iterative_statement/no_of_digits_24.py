#Write a program to accept a number from the user and count the number of digits in the number.
number = input("Enter a number: ")
# Count the number of digits
digit_count = len(number) if number.isdigit() else 0
print(f"The number of digits in {number} is: {digit_count}")