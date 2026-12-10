class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root):
    def validate(node, low=float("-inf"), high=float("inf")):
        # Empty node hamesha valid hota hai
        if node is None:
            return True

        # Current node ki value (low, high) range ke andar honi chahiye
        if not (low < node.val < high):
            return False

        # Left subtree ki max limit node.val hogi, Right ki min limit node.val hogi
        return (
            validate(node.left, low, node.val)
            and validate(node.right, node.val, high)
        )

    return validate(root)


# Test Case 1: Valid BST
#     2
#    / \
#   1   3
t1 = TreeNode(2, TreeNode(1), TreeNode(3))
print("Test 1 (Valid BST):", is_valid_bst(t1))

# Test Case 2: Invalid BST (4 aur 3, root 5 ke right mein hain par 5 se chhote hain)
#     5
#    / \
#   1   4
#      / \
#     3   6
t2 = TreeNode(5)
t2.left = TreeNode(1)
t2.right = TreeNode(4, TreeNode(3), TreeNode(6))
print("Test 2 (Invalid BST):", is_valid_bst(t2))