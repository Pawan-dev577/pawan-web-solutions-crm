def coin_change(coins, amount):
    # Har amount ke liye maximum possible se badi value set karo
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for a in range(1, amount + 1):
        for coin in coins:
            if a - coin >= 0:
                dp[a] = min(dp[a], 1 + dp[a - coin])

    return dp[amount] if dp[amount] != amount + 1 else -1


# Test Cases
print("Test 1 (amount=11):", coin_change([1, 2, 5], 11))
print("Test 2 (amount=3):", coin_change([2], 3))
print("Test 3 (amount=0):", coin_change([1], 0))
print("Test 4 (amount=6):", coin_change([1, 3, 4], 6))