
"""
17. Flip Nested Dictionary
Given a nested dictionary, swap the outer and inner keys. Who becomes the new outer boss?
Input: d = {'x': {'p': 1}, 'y': {'q': 2}}
Expected Output: {'p': {'x': 1}, 'q': {'y': 2}}
"""


#Flip Nested Dictionary
def flip_dictionary():
    d = {'x': {'p': 1},'y': {'q': 2}}
    result = {}
    for outer_key in d:
        for inner_key in d[outer_key]:
            result[inner_key] = {outer_key: d[outer_key][inner_key]}

    print(result)
flip_dictionary()