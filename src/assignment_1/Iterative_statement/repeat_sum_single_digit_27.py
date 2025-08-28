#Write a program to accept a number from the user and find the sum of digits of the number; repeat the operation till the sum gets to be a single digit number.
number = input("Enter a number: ")
# Function to calculate the sum of digits until a single digit is obtained
def sum_of_digits_until_single_digit(num):
    while len(num) > 1:
        num = str(sum(int(digit) for digit in num))
    return num
result = sum_of_digits_until_single_digit(number)
print(f"The final single digit obtained from the sum of digits of {number} is: {result}")