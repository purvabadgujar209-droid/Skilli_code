class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def isEmpty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped",temp.data)
            self.top=self.top.next
            temp=None
    def reverse(self):
        temp=self.top
        while temp:
            s1.push(Node(temp.data))
            temp=temp.next
    def print(self):
        temp=self.top
        print("Stack elements")
        while temp:
            print(temp.data)
            temp=temp.next
            
                
                
        
 
 
 
 
 
 
 
 
 
 
 
    
    
s=Stack()
s1=Stack()
s.push(Node(11))
s.push(Node(21))
s.push(Node(31))
s.push(Node(41))
s.print()
s.pop()
s.pop()
s.print()
s.reverse()
s1.print()