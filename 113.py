class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
class BST:
    def __init__(self):
        
        self.root=None
    def insert(self,new_node):
        if  self.root is None:
            self.root =new_node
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
                        
    def search(self,root,data):
        if root == None:
            return False
        if root.data==data:
            return True
        if root.data>data:
            return self.search(root.left,data)
        return self.search(root.right,data)
        
    def delete(self,root,key):
        if root is None:
            return None
        if key <root.data:
            root.left=self.delete(root.left,key)  
        elif key>root.data:
            root.right=self.delete(root.right,key)  
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            temp = root.right

            while temp.left:
                temp = temp.left

            root.data = temp.data

            root.right = self.delete(root.right, temp.data)

        return root

                        
    def countnode(self,root):
        if root is None:
            return 0
        return 1 + self.countnode(root.left) + self.countnode(root.right)
    
    def count_leaf(self,root):
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        return self.count_leaf(root.left) + self.count_leaf(root.right)
    
        
    def inorder(self,rt):
        if rt == None:
            return 
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)
                
                  
    def preorder(self,rt):
            if rt == None:
                return 
            else:
                print(rt.data, end=" ")
                self.preorder(rt.left)
               
                self.preorder(rt.right)                
    def postorder(self,rt):
        if rt == None:
            return 
        else:
            
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")       
            
    def findminmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print("Min",temp.data)
        temp=self.root
        while temp.right:
            temp=temp.right
        print("\nMax",temp.data)
     
            
            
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
                                   
if b.search(b.root,175):
     print("exist")
else :
    print("not exist")                
root=b.delete(b.root,50)
print("deleted")
b.inorder(b.root)
print()
print("Count Node",b.countnode(b.root))

print("Leaf Node",b.count_leaf(b.root))
