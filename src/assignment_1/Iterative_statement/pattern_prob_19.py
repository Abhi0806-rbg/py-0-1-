#Write a program to print the following output.
rows = 5

# Print the pattern
for i in range(1, rows + 1):
    # Number of stars in each row = 2*i - 1 (odd numbers)
    print("* " * (2 * i - 1))
