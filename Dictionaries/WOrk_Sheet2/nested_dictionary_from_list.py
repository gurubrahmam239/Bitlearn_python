
"""
16. Log Session Nested Dictionary from List
Given a list, build a nested dictionary where each item is a deeper level (like a Russian doll).
Input: lst = ['a', 'b', 'c', 'd']
Expected Output: {'a': {'b': {'c': {'d': {}}}}}
"""
# Create nested dictionary from list
def create_nested_dict():
    lst = ['a', 'b', 'c', 'd']
    d = {}
    for item in reversed(lst):
        d = {item: d}
    print(d)
create_nested_dict()