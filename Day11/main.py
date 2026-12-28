#Queue
#1. simple queue 
class simpleQueue:
  capacity = None
  queue = [None]
  front = None
  rear = None
  count = None
  def __init__(self,c):
    if c <= 0:
      raise ValueError("Queue Capacity Must be Greater Than 0")
    self.capacity = c
    self.queue = [None] * c
    self.front = 0
    self._rear = -1
    self.count = 0
    
    
  #isemptyMethod : used to check queue is underflow 
    
  def isEmpty(self):
    return self.count == 0
    
  # isFull() : used to check is full or not 
  def isFull(self):
    return self.count == self.capacity
  
  #size() : used to return current queue size
  def size(self):
    return self.count
  
  #Enqueue() :used to insert an element 
  def Enqueue(self, data):
    if self.isFull():
      print("queue is full")
      return False
    self._rear = (self._rear + 1) % self.capacity
    self.queue[self._rear] = data
    self.count += 1
    print(f"Enqueued (insertion) succes {data}")
    return True
   
  #Deque() : remove elementfrom front
  def Deque(self):
    if self.isEmpty():
        print("queu is underflow",)
        return True 
    removed = self.queue[self.front]
    self.queue[self.front] = None
    self.front = (self.front + 1)%self.capacity
    self.count -= 1
    
    if self.isEmpty():
        self.front = 0
        self._rear = -1
    
    print(f"Removed ( deque ): {removed}") 
    return removed
  
  #peek() : used to return top element 
  def peek(self):
    if self.isEmpty():
      print("Queue is underflow")
      return None 
    return self.queue[self.front]
    
  #rear(): used to return last element
  def rear(self):
    if self.isEmpty():
      print("empty queue")
      return None
      
    return self.queue[self._rear]
    
  #display(): used to displayqueue elements 
  def displayQueue(self):
    if self.isEmpty():
      print("Empty")
      return
    
    print("FRONT ->", end="")
    for i in range(self.count):
      index = (self.front + i)% self.capacity
      print(self.queue[index], end=" ")
    print("REAR")
    
q = simpleQueue(5)
q.Enqueue(10)
q.Enqueue(20)
q.Enqueue(30)
q.Enqueue(40)
print("\n -------------------")
q.displayQueue()
print("------")
print("Front:",q.peek())
print("\n Rear :",q.rear())
print("\n Size :", q.size())
print("\n Deque:", q.Deque())
q.displayQueue()
print("isEmpty:",q.isEmpty())
print("isFull",q.isFull())