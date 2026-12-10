def permute(nums):
    result = []

    def backtrack(current_path):
        # Base Case: Jab saare numbers path mein aa jayein
        if len(current_path) == len(nums):
            result.append(current_path[:])
            return

        for num in nums:
            # Jo number abhi tak nahi chuna gaya, use try karo
            if num not in current_path:
                current_path.append(num)   # 1. Choose
                backtrack(current_path)    # 2. Explore
                current_path.pop()         # 3. Unchoose (Backtrack)

    backtrack([])
    return result


# Test Cases
print("Test 1 ([1, 2, 3]):", permute([1, 2, 3]))
print("Test 2 ([0, 1]):", permute([0, 1]))
print("Test 3 (['A', 'B']):", permute(["A", "B"]))