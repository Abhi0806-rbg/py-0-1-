#Write a program to print the following output.
# Size of the matrix
size = 3

for i in range(size):
    for j in range(size):
        if i == j:
            print("19", end=" ")
        else:
            print("0", end=" ")
    print()  # next line
