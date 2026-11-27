class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.rear=None
        self.front=None
        
    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.front=self.rear=new_node
            return
        else:
            self.rear.next=new_node
            self.rear=new_node
    def dequeue(self):
        if self.rear is None:
            print("Queue is empty")
            return 
        else:
            temp=self.front
            self.front=temp.next
        if self.front is None:
            self.rear= None
        return temp.data
    def printQ(self):
        temp=self.front
        while temp:
           print(temp.data,end=" ")
           temp=temp.next
        print()
        
            
            
myQueue = Queue()
myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')
print("Queue: ", end="")
myQueue.printQ()
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())
print("Dequeue: ", myQueue.dequeue())           
            

