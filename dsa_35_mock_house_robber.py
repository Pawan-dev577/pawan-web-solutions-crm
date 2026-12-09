def rob_houses(nums):
    prev2 = 0  # Pichhle se pichhle ghar tak ki max kamai
    prev1 = 0  # Pichhle ghar tak ki max kamai

    for money in nums:
        # Ya toh is ghar ko chuno (prev2 + money) ya chhodo (prev1)
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current

    return prev1


# Test Cases
print("Test 1:", rob_houses([1, 2, 3, 1]))
print("Test 2:", rob_houses([2, 7, 9, 3, 1]))
print("Test 3:", rob_houses([5, 3, 4, 11, 2]))