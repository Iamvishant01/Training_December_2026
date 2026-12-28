#Circular QUeue
class CircularQueue:
    capacity = None
    front = None
    rear = None
    queue = [None]
    size = None
    def __init__(self,c):
        if c <= 0:
            raise ValueError("Capacity Can't Be Zero , should be greater than 0 ")
        self.capacity = c 
        self.front = -1
        self.rear = -1
        self.size = 0

    def isEmpty(self):
        return self.size == 0

    def isFull(Self):
        return self.size == self.capacity

    def sizeQueue(self):
        return self.size
    def enQueue(self,data):
        if self.isFull():
            print("Queue is overflow")
    