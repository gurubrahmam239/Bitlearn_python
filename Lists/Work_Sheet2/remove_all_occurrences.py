
"""
Task: Write a Python program to remove all occurrences of a specific element from a list.
Sample input: [1, 2, 3, 2, 4, 2, 5], element to remove: 2
Output: [1, 3, 4, 5]
"""
#Function to remove all occurrences of an element
def remove_element(numbers, element):
    result = [num for num in numbers if num != element]
    print(result)

#Input
numbers = [1, 2, 3, 2, 4, 2, 5]
element = 2

#Function call
remove_element(numbers, element)