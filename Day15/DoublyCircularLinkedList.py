# Doubly circular linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyCircularLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def isEmpty(self):
        return self.head is None

    def addFirst(self, data):
        node = Node(data)

        if self.isEmpty():
            self.head = node
            node.next = node
            node.prev = node
            return
        last = self.head.prev
        node.next = self.head
        node.prev = last
        self.head.prev = node
        last.next = node
        self.head = node

    def addLast(self, data):
        node = Node(data)

        if self.isEmpty():
            self.head = node
            node.next = node
            node.prev = node
            return
        
        last = self.head.prev
        node.next = self.head
        node.prev = last
        last.next = node
        self.head.prev = node

    def addAfter(self, key, data):
        if self.isEmpty():
            print("List is empty")
            return False
        temp = self.head
        while True:
            if temp.data == key:
                node = Node(data)
                node = temp.next

                node.prev = temp
                node.next = node
                temp.next = node
                node.prev = node
                return True
            temp = temp.next
            if temp == self.head:
                break
        print("Value not found")
        return False

    def addBefore():
        pass

    def removeByValue(self, key):
        if self.isEmpty():
            print("List is empty")
            return False
        temp = self.head
        while True:
            if temp.data == key:
                if temp.next == temp:  # Only one node in the list
                    self.head = None
                    return True
                temp.prev.next = temp.next
                temp.next.prev = temp.prev

                if temp == self.head:
                    self.head = temp.next
                return True
            temp = temp.next
            if temp == self.head:
                break
        print("Data not found")
        return False

    def isSearch(self, find):
        if self.isEmpty():
            return False
        position = 1
        temp = self.head
        while True:
            if temp.data == find:
                print("Element found at position:", position)
                return True
            temp = temp.next
            position += 1
            if temp == self.head:
                break   
        print("Data not found")
        return False

    