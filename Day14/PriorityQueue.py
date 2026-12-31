import heapq as h
class PriorityQueue:
    def __init__(self):
        self.h = []
        self.order = 0

    def isEmpty(self):
        return len(self.h) == 0

    #enQueue
    def Enqueue(self,data,priority):
        # Small numbers means -> HIGH Priority !
        # Order Follows FIFO or equal Priority 

        entry = (priority , self.order , data)
        h.heappush(self.h , entry)
        self.order += 1

    #Dequeue
    def Dequeue(self):
        if self.isEmpty():
            print("Priority queue is Empty !")
            return None
        priority,order,data = h.heappop(self.h)
        return data

    # Peek : Return top most variable
    def peek(self):
        if self.isEmpty():
            return None
        priority,order,data = self.h[0]
        return data

    # Display()
    def display(self):
        if self.isEmpty():
            return None

        # Sorted view for display only : heap's internal array
        # is not guaranteed to be fully stored

        ordered_data = sorted(self.h)
        for priority , order , data  in ordered_data:
            print(f"Item : {data} , Priority : {priority}")

pq = PriorityQueue()
print("\n-----------For Numbers------------\n")
pq.Enqueue(10,4)
pq.Enqueue(20,3)
pq.Enqueue(30,3)
pq.Enqueue(40,2)
pq.Enqueue(50,1)
pq.display()

# For Strings
print("\n----------- For Strings --------------\n")
strpq = PriorityQueue()
strpq.Enqueue("Send email", 3)
strpq.Enqueue("Fix urgent bug", 1)
strpq.Enqueue("Attend meeting", 2)
strpq.Enqueue("Submit assignment", 1)

strpq.display()