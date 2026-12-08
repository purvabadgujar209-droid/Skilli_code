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
            print("stck is empty")
        else:
            temp=self.top
            print("popped",temp.data)
            self.top=self.top.next
            temp=None
    def reverse(self):
        temp=self.top
        print("data")
        while temp:
            
            st1.push(Node(temp.data))
            temp=temp.next
            
    def print(self):
        temp=self.top
        print("data")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
      

        
st=Stack()
st1=Stack()
st.push(Node(10))
st.push(Node(100))
st.push(Node(45))
st.push(Node(78))
st.push(Node(90))
st.print()
st.pop()
st.print()
st.reverse()
st1.print() 
            

        