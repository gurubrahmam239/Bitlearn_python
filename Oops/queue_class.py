
"""
19. Queue It Up: Fair Turn for All
Scenario:
Manage waiting lines—like people in a ticket queue.

What you’ll learn:
Implementing a queue (FIFO) in Python
Real-world queue management

Task:
Build a Queue class with enqueue and dequeue methods.

Example:
Enqueue 10, then 20; dequeue once.

Expected Output:
10
"""
#Queue class
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.items:
            return self.items.pop(0)

#Create Queue object
queue = Queue()

#Enqueue elements
queue.enqueue(10)
queue.enqueue(20)

#Dequeue and print element
print(queue.dequeue())