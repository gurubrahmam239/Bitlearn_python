
"""
Task: Write a Python program to insert an element at a specified position in a list.
Sample input: [1, 2, 3, 4], element: 5, position: 2
Output: [1, 2, 5, 3, 4]
"""
#Function to insert an element at a specified position
def insert_element(numbers, element, position):
    numbers.insert(position, element)
    print(numbers)
#Input
numbers = [1, 2, 3, 4]
element = 5
position = 2
#Function call
insert_element(numbers, element, position)