class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_valid_bst(root):
    # हेल्पिंग फ़ंक्शन जो हर नोड को उसकी (low, high) सीमा के अंदर चेक करता है
    def validate(node, low, high):
        # खाली ट्री हमेशा Valid होता है
        if not node:
            return True
        
        # अगर नोड अपनी सीमा से बाहर गया तो Invalid BST है
        if not (low < node.val < high):
            return False
        
        # Left में जाते समय upper limit 'node.val' हो जाएगी
        # Right में जाते समय lower limit 'node.val' हो जाएगी
        return (validate(node.left, low, node.val) and 
                validate(node.right, node.val, high))

    return validate(root, float('-inf'), float('inf'))

# Test Case 1: Valid BST
#       10
#      /  \
#     5    20
#    / \     \
#   3   7     30
valid_tree = TreeNode(10)
valid_tree.left = TreeNode(5, TreeNode(3), TreeNode(7))
valid_tree.right = TreeNode(20, None, TreeNode(30))

# Test Case 2: Invalid BST (6, 10 के right में है लेकिन 10 से छोटा है)
#       10
#      /  \
#     5    20
#         /  \
#        6    30
invalid_tree = TreeNode(10)
invalid_tree.left = TreeNode(5)
invalid_tree.right = TreeNode(20, TreeNode(6), TreeNode(30))

print("Test 1 (Valid Tree):  ", is_valid_bst(valid_tree))    # Expected: True
print("Test 2 (Invalid Tree):", is_valid_bst(invalid_tree))  # Expected: False
# 3. Search in a Binary Search Tree (BST)
def search_bst(root, target):
    if not root:
        return False
    if root.val == target:
        return True
    elif target < root.val:
        return search_bst(root.left, target)
    else:
        return search_bst(root.right, target)

print("Search 7 in BST: ", search_bst(valid_tree, 7))   # Expected: True
print("Search 99 in BST:", search_bst(valid_tree, 99))  # Expected: False