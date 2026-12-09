def generate_subsets(nums):
    result = []

    def backtrack(index, current):
        # Base Case: Jab saare numbers par faisla ho jaye
        if index == len(nums):
            result.append(list(current))
            return

        # Choice 1: Current number ko shamil karo (Take)
        current.append(nums[index])
        backtrack(index + 1, current)

        # Backtrack: Wapas laut kar us number ko hatao
        current.pop()

        # Choice 2: Current number ko chhod do (Not-Take)
        backtrack(index + 1, current)

    backtrack(0, [])
    return result


# Test Cases
print("Test 1 ([1, 2, 3]):", generate_subsets([1, 2, 3]))
print("Test 2 ([0]):", generate_subsets([0]))
print("Test 3 (['a', 'b']):", generate_subsets(['a', 'b']))