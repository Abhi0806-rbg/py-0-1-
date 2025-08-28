#Write a program to accept a number from the user and find the sum of digits in the given number.
number = input("Enter a number: ")
# Calculate the sum of digits
sum_of_digits = sum(int(digit) for digit in number if digit.isdigit())
print(f"The sum of digits in {number} is: {sum_of_digits}")