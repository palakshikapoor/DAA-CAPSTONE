def knapsack(parcels, capacity):
    """
    Solve the 0/1 Knapsack problem using Dynamic Programming.
    Each parcel is either selected once or not selected.
    Returns selected parcels, total weight, and total value.

    Time complexity: O(n * capacity)
    Space complexity: O(n * capacity)
    """
    n = len(parcels)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for current_capacity in range(capacity + 1):
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            if weight <= current_capacity:
                include_value = value + dp[i - 1][current_capacity - weight]
                dp[i][current_capacity] = max(
                    dp[i][current_capacity], include_value
                )

    selected = []
    remaining = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i - 1][remaining]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            remaining -= parcel["weight"]

    selected.reverse()
    total_weight = sum(p["weight"] for p in selected)
    total_value = sum(p["value"] for p in selected)

    return selected, total_weight, total_value, dp
