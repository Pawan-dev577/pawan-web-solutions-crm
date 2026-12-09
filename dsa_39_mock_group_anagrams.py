def group_anagrams(strs):
    groups = {}

    for word in strs:
        # Shabd ke aksharon ko sort karke unique key banao
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    return list(groups.values())


# Test Cases
print("Test 1:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print("Test 2:", group_anagrams(["listen", "silent", "hello"]))
print("Test 3:", group_anagrams(["a"]))