class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                       temp.left=new_node
                       break
                    else:
                       temp=temp.left
                       
                else:
                    if temp.right is None:
                        temp.right=new_node
                        break
                    else:
                        temp=temp.right
                        
    def preorder(self,rt):
        if rt is None:
            return 
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)
            
    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("Min,",temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
        print("Max,",temp.data)
                    
b=BST()
b.insert(Node(10))
b.insert(Node(20))
b.insert(Node(30))
b.insert(Node(40))
b.preorder(b.root)
print("pre")
b.findminmax()