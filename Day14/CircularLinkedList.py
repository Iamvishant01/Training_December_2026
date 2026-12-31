class Node:
    data=None
    next=None
    def __init__(self,d):
        self.data=d
        self.next=None

class CircularLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0

    def size(self):
        return self.size

    def isEmpty(self):
        return self.head is None
    def addFirst(self,data):
        node=Node(data)

        if self.head is None:
            self.head=node
            node.next=self.head
            return
        last=self.head
        while last.next!=self.head:
            last=last.next

        node.next=self.head
        last.next=node
        self.head=node
        self.size+=1

    def addLast(self,data):
        pass
    def isSearch(self,find):
        if self.head is None:
            return False
        temp = self.head 
        position =1

        while true :
            if temp.data== find:
                print("element found ata position :",position)
                return True
            temp=temp.next
            position += 1

            if temp == self.head:
                break;
        print("Value Not Found")
        return False