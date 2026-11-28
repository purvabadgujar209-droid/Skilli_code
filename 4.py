class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
class Stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped",temp.data)
            self.top=self.top.next
            temp=None
    def reverse(self):
        temp=self.top
        while temp:
            st1.push(Node(temp.data))
            temp=temp.next
            
    def print(self):
        temp=self.top
        print("Stack elements")
        while temp:
            print(temp.data)
            temp=temp.next
            
s=Stack()
st1=Stack()
s.push(Node(20))
s.push(Node(40))
s.push(Node(60))
s.push(Node(80))
s.print()
s.pop()
s.pop()
s.print()
s.reverse()
st1.print()
        
            
                    
        
            
            
    
        
        
        
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
      
s1=Stack()
st1=Stack()
s1.push(Node(10))        
s1.push(Node(20))   
s1.push(Node(30))   
s1.push(Node(40))   
s1.push(Node(50))
s1.print() 
s1.pop()
s1.print()
s1.reverse()
st1.print()  
