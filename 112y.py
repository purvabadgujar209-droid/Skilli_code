class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while (temp.next):
                temp=temp.next
                temp.next=new_node
                return
        
    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
        else:
            temp=self.head
            p=1
            while (p!=pos-1):
                temp=temp.next
                new_node.next=temp.next
                temp.next=new_node
    def delete(self,data):
        temp=self.head
        prev=None
        if temp.data==data:
            self.head=self.head.next
        else:
            while(temp.data!=data and temp):
                
                
                
                
            
                
            
            
    