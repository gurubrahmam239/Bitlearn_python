
"""
33. Sort by Values Summation
Sort a dictionary by the sum of its list values, from smallest to largest.
Input: d = {'x': [5,5], 'y': [1,2,3], 'z': [10]}
Expected Output: [('y', [1,2,3]), ('x', [5,5]), ('z', [10])]
"""
#Sort dictionary by sum of list values
def sort_by_sum():
    d = {'x': [5, 5],'y': [1, 2, 3],'z': [10]}
    result = sorted(d.items(), key=lambda item: sum(item[1]))
    print(result)
sort_by_sum()