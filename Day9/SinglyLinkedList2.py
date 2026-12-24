class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class singlylinkedlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def lent(self):
        return self.size

    def isEmpty(self):
        return self.head is None
    
   # -->insert at begining

    def addfirst(self,data):
        no=Node(data)
        no.next=self.head
        self.head=no

        if self.tail is None:
            self.tail=no
        self.size=self.size+1

    def addlast(self,data):
        no=Node(data)
        if self.tail is None:
            self.head=no
            self.tail=no
        else:
            self.tail.next=no
            self.tail=no
        self.size=self.size+1

    def add_at_index(self,index,data):
        if index<0 or index > self.size:
            raise IndexError("Index Out Of Range")
        if index == 0:
            self.addfirst(data)
            return
        if index == self.size:
            self.addlast(data)
            return
        temp = self.head

        for _ in range(index -1):
            temp = temp.next

        node = Node(data)
        node.next = temp.next
        temp.next = node
        temp.next = node
        self.size = self.size+1

    def delete_First(self):
        if self.isEmpty():
            raise IndexError("Linked List is empty")
        remove = self.head.data
        self.head = self.head.next
        self.size -= 1

        if self.head is None:
            self.tail = None
        return remove
    
    def delete_Last(self):
        if self.isEmpty():
            raise IndexError("List is Empty")

        if self.size == 1 :
            return self.delete_First()

        temp = self.head
        while temp.next is not self.tail:
            temp = temp.next

        remove = self.tail.data
        temp.next = None
        self.tail = temp
        self.size = self.size -1 

        return remove

    def delete_at_index(self,index):
        if index < 0 or index >= self.size:
            raise IndexError("Index not found")
        if index == 0 :
            return self.delete_First()
        if index == self.size - 1:
            return self.delete_Last()
        temp = self.head
        for _ in range(index-1):
            temp = temp.next
        remove = temp.next.next
        self.size = self.size -1 
        return remove

    def display(self):
           temp=self.head
           while temp is not None:
               print(temp.data,end="->")
               temp=temp.next


s=singlylinkedlist()
s.addfirst(10)
s.addfirst(20)
s.addfirst(30)
s.addlast(99)
s.add_at_index(2,40)
s.delete_First()
s.delete_Last()
s.delete_at_index(1)
s.display()