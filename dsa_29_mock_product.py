def product_except_self(nums):
    n = len(nums)
    result = [1] * n

    # Step 1: Har element ke left wale numbers ka guna (Prefix)
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Step 2: Har element ke right wale numbers ka guna (Suffix)
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result


# Test Cases
print("Test 1:", product_except_self([1, 2, 3, 4]))
print("Test 2:", product_except_self([-1, 1, 0, -3, 3]))
print("Test 3:", product_except_self([2, 3, 5]))