
"""
19. Reverse the Order
Reverse the order of keys in a dictionary, so the last becomes first and vice versa.
Input: d = {'first': 1, 'second': 2, 'third': 3}
Expected Output: {'third': 3, 'second': 2, 'first': 1}
"""
#Reverse the order of keys in a dictionary
def reverse_dictionary():
    d = {'first': 1,'second': 2,'third': 3}
    result = {}
    for key in reversed(list(d.keys())):
        result[key] = d[key]
    print(result)
reverse_dictionary()