class Node:
    def __init__(self,data):
        self.next=None
        self.data=data
class Queue:
    def __init__(self):
        self.rear=None
        self.front=None
    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.rear=self.front=new_node
            return
        else:
          self.rear.next=new_node
          self.rear=new_node
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp=self.front
            self.front=temp.next
            if self.front is None:
               self.rear is None
            return temp.data
                
                
    def printQueue(self):
        temp=self.front
        print("Queue")
        while temp:
            print(temp.data)
            temp=temp.next
        print()
            
            
            
myQueue = Queue()
myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')
print("Queue: ", end="")
myQueue.printQueue()
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())                 
            
        
            
            
        