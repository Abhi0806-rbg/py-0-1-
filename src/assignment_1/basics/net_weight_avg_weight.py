# Write a program to accept the weight of 5 persons (one by one) and display the net weight and the average weight.
weights = []

# Input weights of 5 persons
for i in range(1, 6):
    weight = float(input(f"Enter the weight of person {i} (in kg): "))
    weights.append(weight)

#  net weight
net_weight = sum(weights)

#  average weight
average_weight = net_weight / len(weights)

print("\n Results ")
print(f"Net weight of 5 persons: {net_weight:.2f} kg")
print(f"Average weight: {average_weight:.2f} kg")
