from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root):
    if root is None:
        return None

    # Left aur Right bacchon ko aapas mein badlo
    root.left, root.right = root.right, root.left

    # Baaki subtree ko bhi invert karo
    invert_tree(root.left)
    invert_tree(root.right)

    return root


# Output check karne ke liye helper function
def get_levels(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res


# Test Case:
#       4
#     /   \
#    2     7
#   / \   / \
#  1   3 6   9
root = TreeNode(4)
root.left = TreeNode(2, TreeNode(1), TreeNode(3))
root.right = TreeNode(7, TreeNode(6), TreeNode(9))

print("Before Invert:", get_levels(root))
inverted_root = invert_tree(root)
print("After Invert :", get_levels(inverted_root))