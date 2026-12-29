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
        self.queue = [None] * c

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.capacity

    def sizeQueue(self):
        return self.size
    def enQueue(self,data):
        if self.isFull():
            print("Queue is overflow")
            return False

        if self.isEmpty():
            self.front = 0

        self.rear = (self.rear + 1 ) % self.capacity
        self.queue[self.rear] = data
        self.size += 1
        return True
    
    def DeQueue(self):
        if self.isEmpty():
            print("Underflow")
            return None
        removed = self.queue[self.front]
        self.queue[self.front] = None #Removed
        self.size -=1

        if self.isEmpty():
            self.front = -1
            self.rear = -1

        else : 
            self.front = (self.front + 1) % self.capacity

        return removed
    def peek_front(self):
        if self.isEmpty():
            print("Underflow")
            return None
        return self.queue[self.front]

    def display_queue(self):
        if self.isEmpty():
            print("Underflow")
            return None
        result =  []
        index = self.front
        for _ in range(self.size):
            result.append(self.queue[index])
            index = (index + 1) % self.capacity
        print("FRONT -> ", result , "<--- REAR")

q = CircularQueue(4)
print("\n ---------------------------------------")
q.enQueue(10)
q.enQueue(20)
q.enQueue(30)
q.enQueue(40)
print ("\n -------------------------------------------")
q.display_queue()
print("\n-----------------------------------------------")
print("removed:", q.DeQueue())
print("Front elemenet : ",q.peek_front())
print("\n --------------------------------------------------------")
print("\n Circular Queue")
q.enQueue(50)
q.display_queue()
