class Node:
     def __init__(self,data):
        self.data=data
        self.next=None
class stack:
    def __init__(self):
        self.top = None
    def IsEmpty(self):
        return self.top is None
    def  maxvalue(self,max):
        count=0
        temp=self.top
        while temp:
            count=count+1
            temp=temp.next
        return count<max
    def push(self,new_node):
        if self.maxvalue(5):
            new_node.next=self.top
            self.top =new_node
        else:
            print("overloaded")
    def pop(self):
        if self.IsEmpty():
            print("empty")
            
        temp=self.top
        print('poped',temp.data)
        self.top=self.top.next
        temp=None
    def reverse(self):
        temp=self.top
        print("reversed")
        while temp:
            st1.push(Node(temp.data))
            temp=temp.next
    def print(self):
        temp=self.top
        while temp:
            print(temp.data)
            temp=temp.next
            

st=stack()
st1=stack()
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
            
         