def knapsack_01(weights, values, capacity):
    n = len(weights)
    
    # (n + 1) x (capacity + 1) की 2D DP टेबल बनाओ, शुरुआत में सब 0 रखो
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # i = 1 से n तक हर सामान को चेक करो
    for i in range(1, n + 1):
        curr_weight = weights[i - 1]
        curr_value = values[i - 1]

        # w = 1 से capacity तक हर बैग साइज़ के लिए अधिकतम कीमत निकालो
        for w in range(1, capacity + 1):
            # विकल्प 1: इस सामान को छोड़ दो
            skip_item = dp[i - 1][w]

            # विकल्प 2: अगर वज़न बैग में आ सकता है, तो इसे बैग में रखो
            if curr_weight <= w:
                take_item = curr_value + dp[i - 1][w - curr_weight]
                dp[i][w] = max(skip_item, take_item)
            else:
                dp[i][w] = skip_item

    return dp[n][capacity]

# Test Case 1 (Expected: 9 -> वज़न 3+4=7, कीमत 4+5=9)
weights1 = [1, 3, 4, 5]
values1 = [1, 4, 5, 7]
print("Max Value for Capacity 7:", knapsack_01(weights1, values1, 7))

# Test Case 2 (Expected: 220 -> वज़न 20+30=50, कीमत 100+120=220)
weights2 = [10, 20, 30]
values2 = [60, 100, 120]
print("Max Value for Capacity 50:", knapsack_01(weights2, values2, 50))