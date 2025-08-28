#Write a program to accept a number and find whether it is even or odd.
num = int(input("Enter a number: "))

# Check whether the number is even or odd
if num % 2 == 0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")
