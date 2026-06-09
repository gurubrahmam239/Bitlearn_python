
"""
Task: Write a Python program to combine two lists into a dictionary.
Sample input: ['a', 'b', 'c'], [1, 2, 3]
Output: {'a': 1, 'b': 2, 'c': 3}
"""
#Function to combine two lists into a dictionary
def lists_to_dict(keys, values):
    result = dict(zip(keys, values))
    print(result)

#Input lists
keys = ['a', 'b', 'c']
values = [1, 2, 3]

#Function call
lists_to_dict(keys, values)