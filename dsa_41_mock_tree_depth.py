class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root):
    # Base Case: Agar node khali hai toh depth 0
    if root is None:
        return 0

    # Left aur Right subtree ki depth nikalo
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    # Dono mein jo bada ho usme current node (+1) jod do
    return 1 + max(left_depth, right_depth)


# Test Case 1:
#       3
#      / \
#     9  20
#       /  \
#      15   7
root1 = TreeNode(3)
root1.left = TreeNode(9)
root1.right = TreeNode(20)
root1.right.left = TreeNode(15)
root1.right.right = TreeNode(7)

print("Test 1 Max Depth:", max_depth(root1))

# Test Case 2:
#   1
#    \
#     2
root2 = TreeNode(1)
root2.right = TreeNode(2)

print("Test 2 Max Depth:", max_depth(root2))
print("Test 3 (Empty Tree):", max_depth(None))