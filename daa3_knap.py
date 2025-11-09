# Fractional Knapsack Problem using Greedy Method

def fractional_knapsack(value, weight, capacity):
    n = len(value)

    # Calculate value/weight ratio
    ratio = []
    for i in range(n):
        ratio.append((value[i] / weight[i], value[i], weight[i]))

    # Sort items by highest ratio
    ratio.sort(reverse=True)

    total_value = 0

    for r, v, w in ratio:
        if capacity == 0:
            break

        if w <= capacity:
            # Take the whole item
            total_value += v
            capacity -= w
        else:
            # Take fraction
            fraction = capacity / w
            total_value += v * fraction
            capacity = 0

    return total_value
# -------- MAIN PROGRAM --------
value = [60, 100, 120]
weight = [10, 20, 30]
capacity = 50

max_value = fractional_knapsack(value, weight, capacity)
print("Maximum value in Knapsack =", max_value)
