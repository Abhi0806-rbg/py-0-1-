#Write a program to accept two numbers from the user and find the bigger of the two.
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Compare the two numbers
if num1 > num2:
    print(f"The bigger number is: {num1}")
elif num2 > num1:
    print(f"The bigger number is: {num2}")