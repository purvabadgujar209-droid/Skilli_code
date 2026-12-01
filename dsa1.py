class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST:
    def __init__(self):
        self.root=None
        self.cnt=0
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                        
                else:
                    if temp.right is None:
                        temp.right =new_node
                        return
                    else:
                        temp=temp.right
                        
                        
    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                key>temp.data
                temp=temp.right
        return False
    def count(self,rt):
        if rt == None:
            return rt
        else:
            self.count(rt.left)
            self.cnt+=1
            self.count(rt.right)
    def leaf(self,rt):
        if rt == None:
            return rt
        if  rt.left is None and rt.right is None:
            print(rt.data,end=" ")
        self.leaf(rt.right)
        self.leaf(rt.left)
    
    
    def inorder(self,rt):
        if rt == None:
            return rt
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)
            
            
    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("Min",temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
            print("Max",temp.data)






















               
            
b=BST()
b.insert(Node(45))
b.insert(Node(65))
b.insert(Node(71))
b.insert(Node(21))
b.inorder(b.root)
print("\nInorder")
# b.preorder(b.root)
# print("\npreorder")
# b.postorder(b.root)
# print("\npostorder")
b.findminmax()
b.count(b.root)
print("Count",b.cnt)                        
                     
b.leaf(b.root)
    
        