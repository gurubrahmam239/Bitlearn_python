
"""
23. Dictionary with Most Pairs
Given multiple dictionaries, find the one with the most key-value pairs (the biggest dictionary wins).
Input: dicts = [{'a': 1, 'b': 2}, {'x': 1, 'y': 2, 'z': 3}, {'k': 9}]
Expected Output: {'x': 1, 'y': 2, 'z': 3}
"""
#Find the dictionary with the most key-value pairs
def biggest_dictionary():
    dicts = [{'a': 1, 'b': 2},{'x': 1, 'y': 2, 'z': 3},{'k': 9}]
    biggest = dicts[0]
    for d in dicts:
        if len(d) > len(biggest):
            biggest = d
    print(biggest)
biggest_dictionary()