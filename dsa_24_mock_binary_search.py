def search_rotated(nums, target):
    low, high = 0, len(nums) - 1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return mid

        # Check karo ki Left half sorted hai ya nahi
        if nums[low] <= nums[mid]:
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        # Warna Right half pakka sorted hoga
        else:
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1

    return -1


# Test Cases
arr = [40, 50, 60, 70, 10, 20, 30]
print("Test 1 (target 20):", search_rotated(arr, 20))
print("Test 2 (target 50):", search_rotated(arr, 50))
print("Test 3 (target 99):", search_rotated(arr, 99))