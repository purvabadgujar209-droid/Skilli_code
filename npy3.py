class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top = None
    def isEmpty(self):
        return self.top is None
    def maxcap(self,maxvalue):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        return count<maxvalue
    def push(self,new_node):
        if self.maxvalue(5):
            new_node.next=self.top
            self.top=new_node
        else:
            print("overload")
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped")
            while temp:
            self.top=self.top.next
            
                
                
            
        
    

        
