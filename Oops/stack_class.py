
"""
15. Stack in Python: Undo That Move!
Scenario:
Log Session a feature like "undo" in a drawing app.

What you’ll learn:
How to build a stack (LIFO) using classes
Using lists for stack operations

Task:
Implement a Stack class with push and pop methods.

Example:
Push 10, then 20; pop an element.

Expected Output:
20
"""

#Stack class
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

#Create Stack object
stack = Stack()

#Push elements
stack.push(10)
stack.push(20)

#Pop and print element
print(stack.pop())
