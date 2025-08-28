#Write a program to accept a number from the user and determine whether it is an Armstrong number or not (Example : 153 is Armstrong 1^3 + 5 ^3 +3 ^3 =153)
number = int(input("Enter a number: "))
# Function to check if a number is an Armstrong number
def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    sum_of_powers = sum(int(digit) ** power for digit in digits)
    return sum_of_powers == num
if is_armstrong(number):
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is not an Armstrong number.")