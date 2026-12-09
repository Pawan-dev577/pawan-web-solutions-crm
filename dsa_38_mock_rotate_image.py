def rotate_matrix_90(matrix):
    n = len(matrix)

    # Step 1: Transpose (Rows aur Columns ko aapas mein badlo)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Har row ko ulta (reverse) kar do
    for row in matrix:
        row.reverse()

    return matrix


# Test Cases
img1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("Test 1 (3x3 Rotated):", rotate_matrix_90(img1))

img2 = [
    [5, 1],
    [2, 4]
]
print("Test 2 (2x2 Rotated):", rotate_matrix_90(img2))