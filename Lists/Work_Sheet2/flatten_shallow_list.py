
"""
Task: Write a Python program to flatten a shallow list.
Sample input: [[1, 2], [3, 4], [5, 6]]
Output: [1, 2, 3, 4, 5, 6]
"""
#Function to flatten a shallow list
def flatten_list(nested_list):
    result = []

    for sublist in nested_list:
        result.extend(sublist)

    print(result)
#Input list
nested_list = [[1, 2], [3, 4], [5, 6]]
#Function call
flatten_list(nested_list)