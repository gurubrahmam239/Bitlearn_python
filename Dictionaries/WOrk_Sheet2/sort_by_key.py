
"""
15. Sort by Key
Organize a scrambled dictionary by key order so that the output is sorted by key.
Input: d = {'b': 2, 'a': 1, 'c': 3}
Expected Output: [('a', 1), ('b', 2), ('c', 3)]
"""
#Sort dictionary by key
def sort_dictionary():
    d = {'b': 2,'a': 1,'c': 3}
    result = sorted(d.items())
    print(result)
sort_dictionary()