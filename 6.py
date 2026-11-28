class Node:
    def __init__(self,data):
        self.right=None
        self.left=None
        self.data=data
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
    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)
                        
    
    def preorder(self,rt):
            if rt is None:
                return
            else:
                print(rt.data,end=" ")
                self.preorder(rt.left)
             
                self.preorder(rt.right)
                
    def postorder(self,rt):
            if rt is None:
                return
            else:
                self.postorder(rt.left)
             
                self.postorder(rt.right)       
                print(rt.data,end=" ")   
    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("\nMin",temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
        print("Max",temp.data)
b=BST()
b.insert(Node(30))
b.insert(Node(60))
b.insert(Node(30))
b.insert(Node(40))
b.insert(Node(50))
b.insert(Node(60))
b.postorder(b.root)
print("\nPost")
b.inorder(b.root)
print("\nIn")
b.preorder(b.root)
print("\nPre")
b.findminmax()
                               
                 