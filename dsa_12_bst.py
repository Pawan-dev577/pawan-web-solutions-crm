class BSTNode:
    def __init__(self, fee: int):
        self.fee = fee
        self.left = None
        self.right = None


def insert_fee(root: BSTNode | None, fee: int) -> BSTNode:
    if root is None:
        return BSTNode(fee)
    if fee < root.fee:
        root.left = insert_fee(root.left, fee)
    else:
        root.right = insert_fee(root.right, fee)
    return root


def get_sorted_fees(root: BSTNode | None, result: list[int]):
    if root is not None:
        get_sorted_fees(root.left, result)   # Pehle chhote numbers (Left)
        result.append(root.fee)              # Phir khud ko (Root)
        get_sorted_fees(root.right, result)  # Phir bade numbers (Right)


# Interview Test Case: Unsorted Client Fees
raw_fees = [8000, 3000, 12000, 2000, 5000, 15000]
bst_root = None

for f in raw_fees:
    bst_root = insert_fee(bst_root, f)

sorted_output = []
get_sorted_fees(bst_root, sorted_output)

print(f"Raw Fees   : {raw_fees}")
print(f"BST Sorted : {sorted_output}")