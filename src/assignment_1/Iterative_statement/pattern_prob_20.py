#Write a program to print the following output.
rows = 5

for i in range(1, rows + 1):
    # increasing part: 1 to i
    for j in range(1, i + 1):
        print(j, end="")

    # decreasing part: i-1 to 1
    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()  # next line
