#Write a program to accept a number from the user; display the natural number series for the entered number (1,2,3,4,…,N) and calculate the sum of this series.
N = int(input("Enter a number: "))

# Display natural number series
print("Natural number series:")
for i in range(1, N + 1):
    print(i, end=" ")
print()  # for new line

# Calculate sum of the series
sum_series = N * (N + 1) // 2  # Using formula for sum of first N natural numbers

# Display the sum
print(f"Sum of natural numbers from 1 to {N} is: {sum_series}")
