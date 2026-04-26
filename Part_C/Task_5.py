# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # delete a node
    def delete_node(self, data):
        temp = self.head

        if temp is not None and temp.data == data:
            self.head = temp.next
            return

        prev = None
        while temp is not None and temp.data != data:
            prev = temp
            temp = temp.next

        if temp is None:
            return

        prev.next = temp.next

    # search element
    def search(self, data):
        temp = self.head
        while temp:
            if temp.data == data:
                return "Element found"
            temp = temp.next
        return "Element not found"

    # display list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# -------- execution --------
ll = LinkedList()

ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)

print("Linked List:")
ll.display()

ll.insert_at_beginning(5)
print("After inserting 5 at beginning:")
ll.display()

ll.delete_node(20)
print("After deleting 20:")
ll.display()

print("Search 30:")
print(ll.search(30))