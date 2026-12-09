class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_linked_list(head):
    prev = None
    curr = head

    while curr is not None:
        # 1. Agle node ka address surakshit rakho
        next_node = curr.next
        # 2. Current node ka teer peeche (prev) ki taraf modo
        curr.next = prev
        # 3. prev aur curr ko ek kadam aage badhao
        prev = curr
        curr = next_node

    return prev


# Helper functions (List banane aur print karne ke liye)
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
head1 = build_list([1, 2, 3, 4, 5])
print("Original 1:", end=" ")
print_list(head1)
reversed1 = reverse_linked_list(head1)
print("Reversed 1:", end=" ")
print_list(reversed1)

head2 = build_list([10, 20])
reversed2 = reverse_linked_list(head2)
print("Reversed 2:", end=" ")
print_list(reversed2)