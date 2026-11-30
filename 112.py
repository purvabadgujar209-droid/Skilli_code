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
            print("stack empty")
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
        print("stack")
        while temp:
            print(temp.data)
            temp=temp.next
            
s=Stack()
st1=Stack()
s.push(Node(1))
s.push(Node(2))
s.push(Node(3))
s.push(Node(4))
s.push(Node(5))
s.print()
s.pop()
s.pop()
s.print()
s.reverse()
st1.print()