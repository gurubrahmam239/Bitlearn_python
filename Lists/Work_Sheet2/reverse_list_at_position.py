
"""
Task: Write a Python function to reverse a list at a specific location.
Sample input: [1, 2, 3, 4, 5, 6], position: 3
Output: [1, 2, 3, 6, 5, 4]
"""
#Function to reverse a list from a specific position
def reverse_at_position(lst, pos):
    result = lst[:pos] + lst[pos:][::-1]
    print(result)

#Input
lst = [1, 2, 3, 4, 5, 6]
position = 3

#Function call
reverse_at_position(lst, position)