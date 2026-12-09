class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_sorted_lists(l1, l2):
    dummy = ListNode(-1)
    tail = dummy

    # Dono lists ke chhote element ko pehle jodte chalo
    while l1 is not None and l2 is not None:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    # Jo bhi list bachi reh gayi ho use seedha aage jod do
    tail.next = l1 if l1 is not None else l2

    return dummy.next


# Helper functions
def build_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    curr = head
    for val in values[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


def print_list(head):
    elements = []
    curr = head
    while curr:
        elements.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(elements) if elements else "Empty")


# Test Cases
l1 = build_list([1, 2, 4])
l2 = build_list([1, 3, 4])
print("Test 1 Merged:", end=" ")
print_list(merge_two_sorted_lists(l1, l2))

l3 = build_list([5, 10, 15])
l4 = build_list([2, 3, 20])
print("Test 2 Merged:", end=" ")
print_list(merge_two_sorted_lists(l3, l4))