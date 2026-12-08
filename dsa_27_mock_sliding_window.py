def longest_unique_substring(s):
    char_set = set()
    left = 0
    max_len = 0

    for right in range(len(s)):
        # Jab tak duplicate character window mein hai, left se hatate jao
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # Naye unique character ko window mein jodo
        char_set.add(s[right])
        # Sabse lambi window ka record update karo
        max_len = max(max_len, right - left + 1)

    return max_len


# Test Cases
print("Test 1 ('abcabcbb'):", longest_unique_substring("abcabcbb"))
print("Test 2 ('bbbbb'):", longest_unique_substring("bbbbb"))
print("Test 3 ('pwwkew'):", longest_unique_substring("pwwkew"))
print("Test 4 ('pawan'):", longest_unique_substring("pawan"))