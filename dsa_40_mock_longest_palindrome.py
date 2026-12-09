def longest_palindromic_substring(s):
    if not s:
        return ""

    longest = ""

    def expand_around_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    for i in range(len(s)):
        # Odd length palindrome (jaise "aba")
        odd_pal = expand_around_center(i, i)
        # Even length palindrome (jaise "abba")
        even_pal = expand_around_center(i, i + 1)

        if len(odd_pal) > len(longest):
            longest = odd_pal
        if len(even_pal) > len(longest):
            longest = even_pal

    return longest


# Test Cases
print("Test 1 ('babad'):", longest_palindromic_substring("babad"))
print("Test 2 ('cbbd'):", longest_palindromic_substring("cbbd"))
print("Test 3 ('racecar'):", longest_palindromic_substring("racecar"))
print("Test 4 ('naman'):", longest_palindromic_substring("naman"))