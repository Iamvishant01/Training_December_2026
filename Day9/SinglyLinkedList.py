# Node represents one element of the singly linked list.
class Node:
    # Initialize a node with data and no next node.
    def __init__(self, data):
        # Store the value inside the node.
        self.data = data
        # Store the reference to the next node; None means no next node.
        self.next = None


# SinglyLinkedList manages nodes using head and tail references.
class SinglyLinkedList:
    # Initialize an empty singly linked list.
    def __init__(self):
        # head points to the first node in the list.
        self.head = None
        # tail points to the last node in the list.
        self.tail = None

    # Add a new node at the end of the list.
    def append(self, data):
        # Create a new node containing the given data.
        new_node = Node(data)

        # Check whether the list is empty.
        if self.head is None:
            # Make the new node the head.
            self.head = new_node
            # Make the new node the tail.
            self.tail = new_node
        else:
            # Connect the current tail to the new node.
            self.tail.next = new_node
            # Update tail to point to the new last node.
            self.tail = new_node


# Create an empty singly linked list.
linked_list = SinglyLinkedList()

# Add elements at the end of the list.
linked_list.append(10)
linked_list.append(20)
linked_list.append(30)

# Print head and tail values.
print("Head:", linked_list.head.data)
print("Tail:", linked_list.tail.data)
