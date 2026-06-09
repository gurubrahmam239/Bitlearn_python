
"""
26. Keys Associated with Values
Find all keys that share the same value. Group keys by their values.
Input: d = {'m': 1, 'n': 2, 'o': 1}
Expected Output: {1: ['m', 'o'], 2: ['n']}
"""
#Group keys by their values
def group_keys():
    d = {'m': 1,'n': 2,'o': 1}
    result = {}
    for key in d:
        value = d[key]
        if value not in result:
            result[value] = []
        result[value].append(key)
    print(result)
group_keys()