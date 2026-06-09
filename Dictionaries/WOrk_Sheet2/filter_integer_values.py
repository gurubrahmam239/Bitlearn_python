
"""
27. Filter Dictionary Values in Heterogeneous Dictionary
Your dictionary has mixed value types. Filter only the integer values into a new dictionary.
Input: d = {'x': 100, 'y': 'hello', 'z': 200}
Expected Output: {'x': 100, 'z': 200}
"""
#Filter only integer values from a dictionary
def filter_integers():
    d = {'x': 100,'y': 'hello','z': 200}
    result = {}
    for key in d:
        if type(d[key]) == int:
            result[key] = d[key]
    print(result)
filter_integers()