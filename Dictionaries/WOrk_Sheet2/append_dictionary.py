
"""

24. Append Dictionary Keys and Values
Append the keys and values of one dictionary to another, keeping the order. Build a bigger dictionary!
Input: d1 = {'one': 1, 'two': 2}, d2 = {'three': 3, 'four': 4}
Expected Output: {'one': 1, 'two': 2, 'three': 3, 'four': 4}

"""
#Append keys and values of one dictionary to another
def append_dictionary():
    d1 = {'one': 1,'two': 2}
    d2 = {'three': 3,'four': 4}
    for key in d2:
        d1[key] = d2[key]
    print(d1)
append_dictionary()