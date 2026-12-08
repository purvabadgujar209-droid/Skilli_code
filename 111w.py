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
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right
                        
    def search(self,key):
        temp=self.root
        while temp:
            if temp.data== key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        return False
    
    def leaf(self,rt):
        if rt==None:
            return rt
        else:
            if rt.right==None and rt.left==None:
                print(rt.data,end=" ")
            else:
                self.leaf(rt.left)
                self.leaf(rt.right)
                
    def count(self,rt):
        if rt==None:
            return rt
        else:
            self.count(rt.left)
            self.cnt+=1
            self.count(rt.right)
    def inorder(self,rt):
        if rt==None:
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
        
    def print(self):
        temp=self.root
        print("data")
        while temp:
            print(temp.data)
            temp=temp.next
            
            
           
                        
                   
                    
                
                        
                   
                       
                    
            
            
            
            
        
        
        
b1=BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(4))
b1.insert(Node(65))
b1.insert(Node(300))
b1.insert(Node(500))
b1.insert(Node(50))
b1.insert(Node(70))
b1.insert(Node(2))
b1.insert(Node(2000))
print("\nInorder: ")
b1.inorder(b1.root)
b1.findminmax()
b1.leaf(b1.root)
print("Leaf")
b1.count(b1.root)
print("Total",b1.cnt)
if b1.search(90):
    print("\nFound the node")
else:
    print("\nNot found")