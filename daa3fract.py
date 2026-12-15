print("Fractional Knapsack using Greedy Strategy")

def knapsack(values, weights, capacity):
    n = len(values)

    # Sort items by value/weight ratio
    order = sorted(range(n), key=lambda i: values[i] / weights[i], reverse=True)

    total_value = 0

    # Select items using greedy strategy
    for i in order:
        if capacity == 0:
            break

        if weights[i] <= capacity:
            total_value += values[i]
            capacity -= weights[i]
        else:
            fraction = capacity / weights[i]
            total_value += values[i] * fraction
            capacity = 0

    return total_value


# Main program
n = int(input("Enter number of items: "))

values = []
weights = []

for i in range(n):
    values.append(int(input(f"Enter value of item {i+1}: ")))
    weights.append(int(input(f"Enter weight of item {i+1}: ")))

capacity = int(input("Enter knapsack capacity: "))

result = knapsack(values, weights, capacity)

print("Maximum total value:", result)
1. Fractional Knapsack is a greedy algorithm used to maximize the total value of items within a given weight capacity.
2. It calculates the value-to-weight ratio of each item and sorts them in descending order.
3. Items with the highest ratio are selected first, and fractions of items can be taken if the remaining capacity is insufficient.
4. It has a time complexity of O(n log n) and is more flexible than 0/1 Knapsack because partial items are allowed.
