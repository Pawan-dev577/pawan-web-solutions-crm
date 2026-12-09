class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next          # 1 kadam aage
        fast = fast.next.next     # 2 kadam aage

        # Agar slow aur fast mil gaye toh cycle pakka hai
        if slow == fast:
            return True

    return False


# Test Case 1: Cycle wali Linked List (1 -> 2 -> 3 -> 4 -> wapas 2 par)
n1 = ListNode(1)
n2 = ListNode(2)
n3 = ListNode(3)
n4 = ListNode(4)
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n2  # Yahan cycle banaya gaya hai

print("Test 1 (Cycle hai):", has_cycle(n1))

# Test Case 2: Bina cycle wali seedhi Linked List (10 -> 20 -> 30 -> None)
a1 = ListNode(10)
a2 = ListNode(20)
a3 = ListNode(30)
a1.next = a2
a2.next = a3

print("Test 2 (Cycle nahi hai):", has_cycle(a1))