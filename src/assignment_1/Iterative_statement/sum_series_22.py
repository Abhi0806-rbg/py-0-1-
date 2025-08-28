#Write a program to accept a number “n” from the user; find the sum of the series 1/23+1/33+1/43……..+1/n3.
n = int(input("Enter a number n: "))
sum_series = 0.0
for i in range(2, n + 1):
    sum_series += 1 / (i ** 3)
print(f"The sum of the series 1/2^3 + 1/3^3 + ... + 1/{n}^3 is: {sum_series:.4f}")