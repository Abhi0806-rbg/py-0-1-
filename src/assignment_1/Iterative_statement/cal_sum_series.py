#Write a program to accept a number “n” from the user; then display the sum of the series 1+1/2+1/3+……….+1/n.
n = int(input("Enter a positive integer n: "))

# Initialize sum
sum_series = 0.0

# Calculate the sum of the series
for i in range(1, n + 1):
    sum_series += 1 / i

print(f"The sum of the series 1 + 1/2 + ... + 1/{n} is: {sum_series:.4f}")
