def rotate_array(nums, k):
    n = len(nums)
    k = k % n  # Agar k n se bada ho toh adjust karo

    # Ek chhota helper function jo list ke ek hisse ko ulta karega
    def reverse(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    # 1. Poori list ko ulta karo
    reverse(0, n - 1)
    # 2. Pehle k elements ko ulta karo
    reverse(0, k - 1)
    # 3. Baaki bache elements ko ulta karo
    reverse(k, n - 1)

    return nums


# Test Cases
print("Test 1:", rotate_array([1, 2, 3, 4, 5, 6, 7], 3))
print("Test 2:", rotate_array([-1, -100, 3, 99], 2))
print("Test 3:", rotate_array([10, 20, 30], 4))