
"""
14. Binary Find Tree: Smart Organization
Scenario:
Organize data for fast searching, like contacts or scores.

What you’ll learn:
Implementing data structures as classes
Recursion in OOP

Task:
Build a BST class with methods for insertion and search.

Example:
Insert numbers and search for 5.

Expected Output:
True or False (depending on search)
"""

#Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

#Binary Search Tree class
class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

#Create BST object
tree = BST()

#Insert values
values = [10, 5, 15, 3, 7]
for value in values:
    tree.root = tree.insert(tree.root, value)

#Search for 5
print(tree.search(tree.root, 5))