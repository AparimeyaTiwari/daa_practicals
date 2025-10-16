def fractional_knapsack(values, weights, capacity):
    n = len(values)
    # Calculate value-to-weight ratio and sort by ratio (descending)
    ratio = [(values[i] / weights[i], weights[i], values[i]) for i in range(n)]
    ratio.sort(reverse=True, key=lambda x: x[0])
    
    total_value = 0.0
    fractions = []
    
    for r, w, v in ratio:
        if capacity >= w:
            # Take the whole item
            total_value += v
            capacity -= w
            fractions.append((v, w, 1.0))
        else:
            # Take fraction of item
            fraction = capacity / w
            total_value += v * fraction
            fractions.append((v, w, fraction))
            capacity = 0
            break
    
    return total_value, fractions


# Driver Code
n = int(input("Enter number of items: "))
values = []
weights = []

for i in range(n):
    v = float(input(f"Enter value of item {i+1}: "))
    w = float(input(f"Enter weight of item {i+1}: "))
    values.append(v)
    weights.append(w)

capacity = float(input("Enter capacity of knapsack: "))

max_value, fractions_taken = fractional_knapsack(values, weights, capacity)

print(f"\nMaximum value obtained: {max_value:.2f}")
print("\nDetails of items taken (value, weight, fraction):")
for v, w, f in fractions_taken:
    print(f"Value: {v:.2f}, Weight: {w:.2f}, Fraction: {f:.2%}")