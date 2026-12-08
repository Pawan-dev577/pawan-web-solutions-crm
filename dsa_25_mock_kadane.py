def max_subarray_sum(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for n in nums[1:]:
        # Agar purana sum ghate mein hai toh naye number se shuruat karo
        current_sum = max(n, current_sum + n)
        # Ab tak ka sabse bada sum record karo
        max_sum = max(max_sum, current_sum)

    return max_sum


# Test Cases
print("Test 1:", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print("Test 2:", max_subarray_sum([5, 4, -1, 7, 8]))
print("Test 3 (All negative):", max_subarray_sum([-8, -3, -6, -2, -5]))