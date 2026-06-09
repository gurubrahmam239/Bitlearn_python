
"""
35. Sort Nested Keys by Value
Sort the keys inside each nested dictionary by their value.
Input: d = {'group1': {'b': 2, 'a': 1}, 'group2': {'c': 3, 'd': 0}}
Expected Output: {'group1': [('a', 1), ('b', 2)], 'group2': [('d', 0), ('c', 3)]}
"""
#Sort keys inside each nested dictionary by value
def sort_nested_keys():
    d = {'group1': {'b': 2, 'a': 1},'group2': {'c': 3, 'd': 0}}
    result = {}
    for group in d:
        result[group] = sorted(d[group].items(), key=lambda item: item[1])
    print(result)
sort_nested_keys()