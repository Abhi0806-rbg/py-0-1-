#Write a program to accept a number from the user and find the reverse of the given number.
number = input("Enter a number: ")
# Reverse the number
reversed_number = number[::-1]
print(f"The reverse of {number} is: {reversed_number}")