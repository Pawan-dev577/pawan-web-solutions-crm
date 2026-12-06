class Node:
    def __init__(self, client_name: str):
        self.data = client_name
        self.next = None  # Agle node ka address


class ClientLinkedList:
    def __init__(self):
        self.head = None

    def add_client(self, name: str):
        new_node = Node(name)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def reverse_list(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next  # Agla node save karo
            curr.next = prev       # Teer ulta ghuma do
            prev = curr            # Prev aage badhao
            curr = next_node       # Curr aage badhao
        self.head = prev

    def display(self):
        curr = self.head
        chain = []
        while curr:
            chain.append(curr.data)
            curr = curr.next
        print(" -> ".join(chain) + " -> None")


# Interview Test Case
crm_chain = ClientLinkedList()
crm_chain.add_client("Apex Clinic")
crm_chain.add_client("Pro Fitness")
crm_chain.add_client("Spice Kitchen")

print("Original Client Chain:")
crm_chain.display()

crm_chain.reverse_list()
print("Reversed Client Chain:")
crm_chain.display()