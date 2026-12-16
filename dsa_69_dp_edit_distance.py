def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    
    # (m + 1) x (n + 1) की 2D DP टेबल बनाओ
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Base Cases: अगर एक शब्द खाली है, तो दूसरे शब्द की लंबाई जितने ही ऑपरेशंस लगेंगे
    for i in range(m + 1):
        dp[i][n] = m - i
    for j in range(n + 1):
        dp[m][j] = n - j

    # नीचे-दाएँ से ऊपर-बाएँ की तरफ़ टेबल भरो
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if word1[i] == word2[j]:
                # अक्षर मैच हो गया -> कोई नया ऑपरेशन नहीं लगेगा
                dp[i][j] = dp[i + 1][j + 1]
            else:
                # Insert, Delete, Replace में से जो सबसे कम हो + 1
                dp[i][j] = 1 + min(
                    dp[i][j + 1],      # Insert
                    dp[i + 1][j],      # Delete
                    dp[i + 1][j + 1]   # Replace
                )

    return dp[0][0]

# Test Cases
print("Edit Distance ('horse' -> 'ros'):        ", min_distance("horse", "ros"))          # Expected: 3
print("Edit Distance ('intention' -> 'execution'):", min_distance("intention", "execution"))  # Expected: 5