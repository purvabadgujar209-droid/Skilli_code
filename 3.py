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
                iftemp=temp.right:
                    temp.right=new_node
                else:
                    temp=self.root
    def findmaxmin(self):
        if temp=self.root:
            while temp:
                temp=temp.left
             print("min",temp.data)
        else:
            
          if temp=self.root:
                while temp:
                    temp=temp.right
                print("max",temp.data)      
                
                
        
                        
b=BST()
b.insert(Node(10))
b.insert(Node(20))
b.insert(Node(30))
b.insert(Node(40))
b.insert(Node(50))
print("\nInserted")
b.inorder(b.root)
print("\nInordr")
b.postorder(b.root)
print("\nPostordr")
b.preorder(b.root)
print("\nPreordr")
b.findminmax()
                        
                                            
                                                                 
                        
                                                                                                                                