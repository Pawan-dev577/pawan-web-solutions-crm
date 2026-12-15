class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def kth_smallest(root, k):
    # हम Iterative Inorder (Stack) इस्तेमाल कर रहे हैं ताकि k मिलते ही तुरंत रुक सकें!
    stack = []
    current = root
    count = 0
    
    while current or stack:
        # 1. जितना हो सके उतना Left (सबसे छोटे नंबर की तरफ़) जाओ
        while current:
            stack.append(current)
            current = current.left
            
        # 2. अब सबसे छोटा बचा हुआ नोड बाहर निकालो
        current = stack.pop()
        count += 1
        
        # 3. अगर यह k-वां नोड है, तो यहीं से आंसर लौटा दो!
        if count == k:
            return current.val
            
        # 4. अब इसके Right subtree की तरफ़ चलो
        current = current.right

# Sample BST (Sorted order: 3, 5, 7, 10, 20, 30)
#        10
#       /  \
#      5    20
#     / \     \
#    3   7     30

root = TreeNode(10)
root.left = TreeNode(5, TreeNode(3), TreeNode(7))
root.right = TreeNode(20, None, TreeNode(30))

print("1st Smallest:", kth_smallest(root, 1))  # Expected: 3
print("3rd Smallest:", kth_smallest(root, 3))  # Expected: 7
print("5th Smallest:", kth_smallest(root, 5))  # Expected: 20