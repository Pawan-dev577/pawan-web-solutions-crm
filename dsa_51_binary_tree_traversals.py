class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Inorder Traversal: Left -> Root -> Right
def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)

# 2. Preorder Traversal: Root -> Left -> Right
def preorder(root):
    if not root:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)

# 3. Postorder Traversal: Left -> Right -> Root
def postorder(root):
    if not root:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]

# Sample Tree:
#       10
#      /  \
#     5    20
#    / \     \
#   3   7     30

root = TreeNode(10)
root.left = TreeNode(5, TreeNode(3), TreeNode(7))
root.right = TreeNode(20, None, TreeNode(30))

print("Inorder:  ", inorder(root))
print("Preorder: ", preorder(root))
print("Postorder:", postorder(root))
# 4. Total Nodes Count
def count_nodes(root):
    if not root:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

# 5. Maximum Depth / Height of Tree
def tree_height(root):
    if not root:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))

print("Total Nodes:", count_nodes(root))
print("Tree Height:", tree_height(root))