
"""
21. Remove High-Value Keys
Remove all keys whose value is greater than a given number. Ignore non-numeric values.
Input: d = {'a': 5, 'b': 10, 'c': 15, 'd': 'big'}, limit = 10
Expected Output: {'a': 5, 'b': 10, 'd': 'big'}
"""
#Remove keys with values greater than the limit
def remove_high_values():
    d = {'a': 5,'b': 10,'c': 15,'d': 'big'}
    limit = 10
    result = {}
    for key in d:
        if type(d[key]) == int:
            if d[key] <= limit:
                result[key] = d[key]
        else:
            result[key] = d[key]
    print(result)
remove_high_values()