# 0-1 Knapsack using Dynamic Programming

def knapsack(weights, profits, capacity):
    n = len(profits)

    # DP table (n+1) × (capacity+1)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            # If item can be included
            if weights[i - 1] <= w:
                dp[i][w] = max(profits[i - 1] + dp[i - 1][w - weights[i - 1]],
                               dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


# -------- MAIN PROGRAM --------
weights = [3, 4, 6, 5]
profits = [2, 3, 1, 4]
capacity = 8

max_profit = knapsack(weights, profits, capacity)
print("Maximum Profit =", max_profit)
