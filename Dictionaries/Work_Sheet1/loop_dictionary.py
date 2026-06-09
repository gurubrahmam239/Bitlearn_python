
"""
6. Loop Dictionaries
Iterating over dictionaries lets you process or filter keys and values.
Loop and print all keys in d = {'a': 10, 'b': 20, 'c': 30}.
Loop and print all values in the same dictionary.
Loop and print each key and its value together.
Print only the subjects with marks above 60 from scores = {'math': 75, 'science': 55, 'english': 82}.
Sample Output:
math
english
"""
#Loop Dictionaries Using Functions
#1. Print all keys
def print_keys():
    d = {'a': 10, 'b': 20, 'c': 30}
    print("Keys:")
    for key in d:
        print(key)
#2. Print all values
def print_values():
    d = {'a': 10, 'b': 20, 'c': 30}

    print("\nValues:")
    for value in d.values():
        print(value)
#3. Print key and value together
def print_key_value():
    d = {'a': 10, 'b': 20, 'c': 30}

    print("\nKey and Value:")
    for key, value in d.items():
        print(key, value)
#4. Print subjects with marks above 60
def high_scores():
    scores = {
        'math': 75,
        'science': 55,
        'english': 82
    }
    print("\nSubjects Above 60:")
    for subject, mark in scores.items():
        if mark > 60:
            print(subject)
#Function Calls
print_keys()
print_values()
print_key_value()
high_scores()