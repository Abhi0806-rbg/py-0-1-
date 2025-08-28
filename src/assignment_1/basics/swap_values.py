# Write a program to accept two numbers from the user and swap their values. (Example: x=12, y=15; after swapping x=15, y=12)
x = int(input("Enter the first number (x): "))
y = int(input("Enter the second number (y): "))
#before
print("Before swapping: x =", x, ", y =", y)

# AfterSwap the values
x, y = y, x

# Display swapped values
print("After swapping: x =", x, ", y =", y)
