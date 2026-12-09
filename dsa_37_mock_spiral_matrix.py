def spiral_order(matrix):
    if not matrix:
        return []

    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        # 1. Left se Right (Top row)
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        # 2. Top se Bottom (Right column)
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        # 3. Right se Left (Bottom row)
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        # 4. Bottom se Top (Left column)
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result


# Test Cases
m1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Test 1 (3x3):", spiral_order(m1))

m2 = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12]
]
print("Test 2 (3x4):", spiral_order(m2))