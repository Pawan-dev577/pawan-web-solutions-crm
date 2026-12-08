def max_water_container(heights):
    left, right = 0, len(heights) - 1
    max_water = 0

    while left < right:
        # Chaudai aur chhoti deewar ki unchai se paani nikalo
        width = right - left
        current_height = min(heights[left], heights[right])
        area = width * current_height

        # Sabse zyada paani ka record update karo
        max_water = max(max_water, area)

        # Jo deewar chhoti hai us wale pointer ko aage badhao
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return max_water


# Test Cases
print("Test 1:", max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]))
print("Test 2:", max_water_container([1, 1]))
print("Test 3:", max_water_container([4, 3, 2, 1, 4]))