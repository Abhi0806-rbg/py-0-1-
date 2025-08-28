#Write a program to print the following output.

num = 1

# Row 1 - 1 number
print(num)
num += 1

# Row 2 - 2 numbers
for _ in range(2):
    print(num, end=" ")
    num += 1
print()

# Row 3 - 4 numbers
for _ in range(4):
    print(num, end=" ")
    num += 1
print()

# Row 4 - 4 numbers
for _ in range(4):
    print(num, end=" ")
    num += 1
print()
