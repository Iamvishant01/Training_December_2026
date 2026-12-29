class Node:
    data = None 
    left_edge = None
    right_edge = None
    def __init__(self,d):
        self.data = d 
        self.left = None
        self.right = None
class Tree:
    root = None
    def __init__(self):
        self.root = None

    def preorder(self,node): #Root left right
        if node is None:
            return
        print(node.data, end="")
        self.preorder(node.left) #Recursion
        self.preorder(node.right) #Recursion

    def Inorder(self,node): #left root right
        if node is None:
            return
        self.Inorder(node.left)#Left
        self.Inorder(node.data,end="") #Root
        self.Inorder(node.right)#right

    def PostOrder(self,node): #Left right root
        if node is None:
            return
        self.PostOrder(node.left)
        self.PostOrder(node.right)
        self.PostOrder(node.data,end="")
