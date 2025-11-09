# Fractional Knapsack Problem using Greedy Method

def fractional_knapsack(profit, weight, capacity):
    n = len(profit)

    # Calculate profit/weight ratio
    ratio = []
    for i in range(n):
        ratio.append((profit[i] / weight[i], profit[i], weight[i]))

    # Sort items by highest ratio
    ratio.sort(reverse=True)

    total_profit = 0

    for r, p, w in ratio:
        if capacity == 0:
            break

        if w <= capacity:
            # take full item
            total_profit += p
            capacity -= w
        else:
            # take fraction
            fraction = capacity / w
            total_profit += p * fraction
            capacity = 0

    return total_profit


# -------- MAIN PROGRAM --------
profit = [10, 15, 7, 8, 9, 4]
weight = [1, 3, 5, 4, 1, 3]
capacity = 15

max_profit = fractional_knapsack(profit, weight, capacity)
print("Maximum Profit =", max_profit)
