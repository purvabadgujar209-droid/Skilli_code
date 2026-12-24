class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top = None
    def isEmpty(self):
        return self.top is None
    def maxcap(self,maxnum):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
            
        return count<=maxnum
    def push(self,new_node):
        if self.maxnum(5):
            
            new_node.next=self.top
            self.top=new_node
        else:
            print("overloaded")
            
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp=self.top
            print("Poeped",temp.data)
  
            self.top.next=self.top
            temp=None
    def revrese(self):
        temp=self.top
        while temp:
            st.push(Node(temp.data))
            temp
    def print(self):
        temp=self.top
        print("elements")
        while temp:
            print(temp.data)
            temp=temp.next
            
            

            
        
    
        
        
    
    

