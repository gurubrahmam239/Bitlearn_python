
"""
32. Sort Dictionary Keys and Values List
Sort a dictionary by keys, and also sort the values list of each key.
Input: d = {'c': [3,1], 'a': [2,4], 'b': [5,1]}
Expected Output: [('a', [2,4]), ('b', [1,5]), ('c', [1,3])]
"""
#Sort dictionary keys and values
def sort_dict():
    d = {'c': [3, 1],'a': [2, 4],'b': [5, 1]}
    result = []
    for key in sorted(d):
        result.append((key, sorted(d[key])))
    print(result)
sort_dict()