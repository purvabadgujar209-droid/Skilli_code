class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top = None
    def isEmpty(self):
        return self.top is None
    def maxcap(self,maxsize):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        return count<maxsize
    def push(self,new_node):
        if self.maxcap(5):
            new_node.next=self.top
            self.top=new_node
        else:
            print("Stack is overloaded")
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp=self.top
            print("poped",temp.data)
            self.top=self.top.next
            temp= None
    def reverse(self):
        temp=self.top
        while temp:
            st1.push(Node(temp.data))
            temp=temp.next
            
    def print(self):
        temp=self.top
        print("elements")
        while temp:
            print(temp.data)
            temp=temp.next
            
st=Stack()
st1=Stack()
st.push(Node(10))
st.push(Node(100))
st.push(Node(45))
st.push(Node(78))
st.push(Node(90))
st.push(Node(80))
st.push(Node(50))
st.print()
st.pop()
st.print()
st.reverse()
st1.print()