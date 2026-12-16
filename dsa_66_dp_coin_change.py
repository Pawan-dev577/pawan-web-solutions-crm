def coin_change(coins, amount):
    # dp[a] = 'a' रुपये बनाने के लिए कम से कम सिक्के (शुरुआत में amount + 1 यानी infinity जैसा मान)
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0  # 0 रुपये के लिए 0 सिक्के

    # 1 से लेकर amount तक हर रकम के लिए सबसे कम सिक्के निकालो
    for a in range(1, amount + 1):
        for c in coins:
            if a - c >= 0:
                dp[a] = min(dp[a], 1 + dp[a - c])

    # अगर dp[amount] अपडेट नहीं हुआ, तो रकम बनाना नामुमकिन है (-1)
    return dp[amount] if dp[amount] != amount + 1 else -1

# Test Cases
print("Min coins for 11 using [1, 2, 5]:", coin_change([1, 2, 5], 11))  # Expected: 3 (5 + 5 + 1)
print("Min coins for 6 using [1, 3, 4]: ", coin_change([1, 3, 4], 6))   # Expected: 2 (3 + 3)
print("Min coins for 3 using [2]:       ", coin_change([2], 3))         # Expected: -1 (नामुमकिन)