class node:
    def __init__(self,d):
        self.data=d
        self.next=None
class singlylinkedlist:
    head=None
    tail=None
    size=None
    def __init__(self):
        self.head
        self.tail
        self.size=0

    def lent(self):
        return self.size

    def isEmpty(self):
        return self.head is None
    
   # -->insert at begining

    def addfirst(self,data):
        no=node(data)
        no.next=self.head
        self.head=no

        if self.tail is None:
            self.tail=no
            self.size=self.size+1

    def addlast(self,data):
        no=node(data)
        if self.tail is None:
            self.tail=self.tail=self.head=node
        else:
            self.tail.next=no
            self.tail=node
            self.size=self.size+1

    def add_at_index(self,index,data):
        if index<=0 or index > self.size:
            raise IndexError("Index Out Of Range")
        if index == 0:
            self.addfirst(data)
            return
        if index == self.size:
            self.addlast(data)
            return
    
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
s.display()