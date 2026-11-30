class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        
        self.front=None
        self.rear=None
        
    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.rear=self.front=new_node
            return
        else:
            self.rear.next=new_node
            self.rear=new_node
            
    def dequeue(self):
        if self.rear is None:
            print("empty")
        else:
            temp=self.front
            self.front=temp.next
            if self.front is None:
                self.rear=None
            return temp.data
    def printQ(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()
                
                  
        
q=Queue()
q.enqueue("A")
q.enqueue("B")
q.enqueue("C")
q.enqueue("D")
q.printQ()
q.dequeue()
q.printQ()