from collections import deque as d

class Node:
    data = None
    left = None
    right = None
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def preorder(self, node):
        if node is None:
            return
        print(node.data, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return
        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data, end=" ")

    def LevelOrder(self):
        if self.root is None:
            return

        queue = d([self.root])
        while queue:
            temp = queue.popleft()
            print(temp.data, end=" ")
            if temp.left:
                queue.append(temp.left)
            if temp.right:
                queue.append(temp.right)

    def countNode(self,node):
        if node is None:
            return 0
        return 1 + self.countNode(node.left) + self.countNode(node.right)

    def Height(self,node):
        if node is None:
            return 0
        return 1 + max(self.Height(node.left), self.Height(node.right))
    


tree = BinaryTree()
tree.root = Node("A")
tree.root.left = Node("B")
tree.root.right = Node("C")
tree.root.left.left = Node("D")
tree.root.left.right = Node("E")
tree.root.right.left = Node("F")

print("Preorder:")
tree.preorder(tree.root)

print("\nInorder:")
tree.inorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)

print("\nLevel Order:")
tree.LevelOrder()

print("\nHeight:", tree.Height(tree.root))
print("Count Node:", tree.countNode(tree.root))