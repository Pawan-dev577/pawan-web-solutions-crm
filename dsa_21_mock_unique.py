def first_unique_char(s):
    count = {}

    # Step 1: Har akshar ki ginti (Frequency) store karo
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    # Step 2: Shuru se check karo ki kiska count 1 hai
    for i in range(len(s)):
        if count[s[i]] == 1:
            return s[i], i  # Akshar aur uska index dono wapas bhejo

    return -1


# Test Cases
print("Test 1 ('swiss'):", first_unique_char("swiss"))
print("Test 2 ('pawan'):", first_unique_char("pawan"))
print("Test 3 ('aabb'):", first_unique_char("aabb"))