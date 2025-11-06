#Implementation of merging two sorted singly linked lists
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

def merge_sorted_lists(l1, l2):
    dummy = Node(0)
    tail = dummy

    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    tail.next = l1 if l1 else l2
    return dummy.next
# Example usage:
if __name__ == "__main__":
    list1 = LinkedList()
    list1.insert(1)
    list1.insert(3)
    list1.insert(5)

    list2 = LinkedList()
    list2.insert(2)
    list2.insert(4)
    list2.insert(6)

    print("List 1:")
    list1.print_list()
    print("List 2:")
    list2.print_list()

    merged_head = merge_sorted_lists(list1.head, list2.head)
    merged_list = LinkedList()
    merged_list.head = merged_head

    print("Merged List:")
    merged_list.print_list()
    