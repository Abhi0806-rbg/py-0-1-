#Write a program to accept a number “n” from the user; then display the series 1,3,5,7,9,…,n and find the sum of the numbers in this series.
n = int(input("Enter a number: "))

# Initialize sum
sum_odd = 0

print("Odd number series:")

# Loop through numbers from 1 to n
for i in range(1, n + 1, 2):
    print(i, end=" ")
    sum_odd += i

print()  # New line

# Display the sum
print(f"Sum of odd numbers from 1 to {n} is: {sum_odd}")
