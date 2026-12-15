class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def lowest_common_ancestor_bst(root, p, q):
    current = root
    
    while current:
        # 1. दोनों नोड current से छोटे हैं -> बाएँ (Left) चलो
        if p < current.val and q < current.val:
            current = current.left
            
        # 2. दोनों नोड current से बड़े हैं -> दाएँ (Right) चलो
        elif p > current.val and q > current.val:
            current = current.right
            
        # 3. यहीं रास्ता बँट रहा है (या एक नोड खुद current है) -> यही LCA है!
        else:
            return current.val

# Sample BST:
#        10
#       /  \
#      5    20
#     / \     \
#    3   7     30

root = TreeNode(10)
root.left = TreeNode(5, TreeNode(3), TreeNode(7))
root.right = TreeNode(20, None, TreeNode(30))

print("LCA of 3 and 7:  ", lowest_common_ancestor_bst(root, 3, 7))    # Expected: 5
print("LCA of 3 and 30: ", lowest_common_ancestor_bst(root, 3, 30))   # Expected: 10
print("LCA of 5 and 3:  ", lowest_common_ancestor_bst(root, 5, 3))    # Expected: 5