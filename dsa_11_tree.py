class TreeNode:
    def __init__(self, role: str):
        self.role = role
        self.left = None
        self.right = None


def max_tree_depth(root: TreeNode | None) -> int:
    if root is None:
        return 0
    left_depth = max_tree_depth(root.left)
    right_depth = max_tree_depth(root.right)
    return 1 + max(left_depth, right_depth)


# Interview Test Case: Company Hierarchy Tree
#         CEO (Level 1)
#        /             \
#   Tech Lead       Sales Lead (Level 2)
#     /
# Developer (Level 3)

ceo = TreeNode("CEO")
ceo.left = TreeNode("Tech Lead")
ceo.right = TreeNode("Sales Lead")
ceo.left.left = TreeNode("Developer")

print(f"Company Hierarchy Max Depth: {max_tree_depth(ceo)} levels")