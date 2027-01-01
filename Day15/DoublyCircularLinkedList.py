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
                nodenxt = temp.next

                node.prev = temp
                node.next = nodenxt
                temp.next = node
                nodenxt.prev = node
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

    def displayForward(self):
        if self.isEmpty():
            print("Doubly Linked List is Empty")
            return
        temp = self.head
        while True:
            print(temp.data , end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("( Back to Head)")

    def displayBackward(self):
        if self.isEmpty():
            print("Linked List is empty")
            return

        temp = self.head.prev
        while True:
            print(temp.data , end=" <--> ")
            temp = temp.prev
            if temp == self.head.prev: #if wrong remove head
                break
        print("(Back to tail)")

    def length(self):
        if self.isEmpty():
            return 0
        count = 0 
        temp = self.head
        while True:
            count += 1
            temp = temp.next
            if temp == self.head:
                break
        return count

dcl = DoublyCircularLinkedList()
dcl.addFirst(10)
dcl.addFirst(20)
dcl.addFirst(30)
dcl.addFirst(40)
dcl.addFirst(50)
dcl.addLast(99)
print("-------------------")
print("Display Forward: \n")
dcl.displayForward()
print("\n-------------------")
print("Display Backward: \n")
dcl.displayBackward()

print("\n---------Insert After----------")
dcl.addAfter(20,25)
dcl.displayForward()
# print("\n---------Insert Before----------")
# # dcl.addBefore(10,5)
# dcl.displayForward()

print("\n-----length-------")
print("Length of the list is:", dcl.length())

dcl.isSearch(25)
print("-------------------")
dcl.removeByValue(10)

print("\nLinked list after deletion of 10:")
dcl.displayForward()