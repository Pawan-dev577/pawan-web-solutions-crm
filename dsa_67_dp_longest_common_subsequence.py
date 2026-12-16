def longest_common_subsequence(text1, text2):
    m, n = len(text1), len(text2)
    
    # (m + 1) x (n + 1) की 2D DP टेबल बनाओ, शुरुआत में सब 0 रखो
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # नीचे-दाएँ (Bottom-Right) से ऊपर-बाएँ (Top-Left) की तरफ़ टेबल भरो
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if text1[i] == text2[j]:
                # अक्षर मैच हो गया -> 1 + तिरछा पिछला मान
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                # अक्षर मैच नहीं हुआ -> नीचे या दाएँ में से बड़ा मान लो
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

    return dp[0][0]

# Test Cases
print("LCS of 'abcde' and 'ace':", longest_common_subsequence("abcde", "ace"))  # Expected: 3 ("ace")
print("LCS of 'abc' and 'abc':  ", longest_common_subsequence("abc", "abc"))    # Expected: 3 ("abc")
print("LCS of 'abc' and 'def':  ", longest_common_subsequence("abc", "def"))    # Expected: 0 (कुछ कॉमन नहीं)