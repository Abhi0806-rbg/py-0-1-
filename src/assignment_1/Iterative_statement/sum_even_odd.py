#Write a program to accept a number,calculate the sum of all even numbers from 0 till the given number; similarly repeat the same for the odd numbers; then display these two sums. (Example: input number 6; sum of even numbers = 0+2+4+6 =12, sum of odd numbers = 1+3+5 = 9)
num = int(input("Enter a number: "))

# Initialize sums
sum_even = 0
sum_odd = 0

# Calculate sums
for i in range(num + 1):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odd += i


print(f"Sum of even numbers from 0 to {num} = {sum_even}")
print(f"Sum of odd numbers from 0 to {num} = {sum_odd}")
