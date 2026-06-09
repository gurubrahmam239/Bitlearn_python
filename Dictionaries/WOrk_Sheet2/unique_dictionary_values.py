
"""
25. Extract Unique Dictionary Values
Extract all unique values from the dictionary. How many distinct items are there?
Input: d = {'a': 1, 'b': 2, 'c': 2, 'd': 3}
Expected Output: [1, 2, 3]
"""
#Extract unique values from a dictionary
def unique_values():
    d = {'a': 1,'b': 2,'c': 2,'d': 3}
    result = list(set(d.values()))
    print(result)
unique_values()