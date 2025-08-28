#Write a program to print the Fibonacci series up to the number 34. (Example: 0,1,1,2,3,5,8,13,…Series starts with 0 and 1, the succeeding numbers of the series are arrived by adding the previous 2 numbers.)
# Initialize the first two Fibonacci numbers
a, b = 0, 1

print("Fibonacci series up to 34:")

# Print the series until the next number exceeds 34
while a <= 34:
    print(a, end=", " if a < 34 else "\n")
    a, b = b, a + b
