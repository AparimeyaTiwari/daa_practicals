def knapsack(values, weights, capacity):
    n = len(values)
    # Create DP table
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # Build table in bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                # Max of including or excluding current item
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], 
                               dp[i - 1][w])
            else:
                # Can't include current item
                dp[i][w] = dp[i - 1][w]
    
    # Maximum value
    max_value = dp[n][capacity]
    
    # Backtrack to find selected items
    w = capacity
    items_selected = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            items_selected.append(i)
            w -= weights[i - 1]
    
    items_selected.reverse()
    return max_value, items_selected


# Driver Code
n = int(input("Enter number of items: "))
values = []
weights = []

for i in range(n):
    v = int(input(f"Enter value of item {i+1}: "))
    w = int(input(f"Enter weight of item {i+1}: "))
    values.append(v)
    weights.append(w)

capacity = int(input("Enter capacity of knapsack: "))

max_value, items_selected = knapsack(values, weights, capacity)

print(f"\nMaximum value obtained: {max_value}")
print(f"Items included in the knapsack: {items_selected}")