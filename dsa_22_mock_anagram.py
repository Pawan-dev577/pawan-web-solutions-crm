def is_anagram(s, t):
    # Step 1: Lambai barabar nahi toh seedha False
    if len(s) != len(t):
        return False

    count = {}

    # Step 2: Ek hi loop mein s ke akshar jodo aur t ke ghatao
    for i in range(len(s)):
        count[s[i]] = count.get(s[i], 0) + 1
        count[t[i]] = count.get(t[i], 0) - 1

    # Step 3: Check karo ki har akshar ka balance 0 hai ya nahi
    for val in count.values():
        if val != 0:
            return False

    return True


# Test Cases
print("Test 1 ('listen', 'silent'):", is_anagram("listen", "silent"))
print("Test 2 ('rat', 'car'):", is_anagram("rat", "car"))
print("Test 3 ('pawan', 'nawap'):", is_anagram("pawan", "nawap"))