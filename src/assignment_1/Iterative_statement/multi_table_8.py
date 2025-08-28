# Write a program to accept a number from the user and print its multiplication table (upto “times 10”).
num = int(input("Enter a number: "))

# Print multiplication table up to 10
print(f"\nMultiplication table for {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
