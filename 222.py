class Node:
    def __init__(self, value, pr):
        self.data = value
        
        self.next = None
        
# Implementation of Priority Queue
class PriorityQueue:
    
    def __init__(self):
        self.front = None
        self.rear=None
    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.rear =new_node
        else:
            self.rear=self.front=new_node
            
            
        
        
    
    