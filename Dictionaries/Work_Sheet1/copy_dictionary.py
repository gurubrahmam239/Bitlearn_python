
"""
7. Copy Dictionaries
Copying dictionaries is critical when you need to manipulate data without affecting the original.
Make a shallow copy of d = {'p': 2, 'q': 3} and print the copy.
Show what happens when you do b = a with a = {'x': [1, 2]} and then modify b['x']. What happens to a?
Log Session a copy of original = {'car': 'red', 'bike': 'blue'}. Change the 'car' in the copy to 'green' and print both dictionaries.
Expected Output: Original remains unchanged.
Explain (with code) the difference between a shallow copy and a deep copy using a nested dictionary. Show the effect of changing an inner list
"""
#Copy Dictionaries Using Functions
import copy
#1. Shallow copy
def shallow_copy():
    d = {'p': 2, 'q': 3}
    d_copy = d.copy()
    print("Shallow Copy:")
    print(d_copy)
#2. Assignment copy
def assignment_copy():
    a = {'x': [1, 2]}
    b = a
    b['x'].append(3)
    print("\nDictionary a:")
    print(a)
    print("Dictionary b:")
    print(b)
#3. Copy and modify
def copy_and_modify():
    original = {'car': 'red', 'bike': 'blue'}
    copied = original.copy()
    copied['car'] = 'green'
    print("\nOriginal:")
    print(original)
    print("Copied:")
    print(copied)
#4. Shallow copy vs Deep copy
def deep_vs_shallow():
    original = {
        'numbers': [1, 2, 3]
    }
    shallow = original.copy()
    deep = copy.deepcopy(original)
    shallow['numbers'].append(4)
    deep['numbers'].append(5)
    print("\nOriginal:")
    print(original)
    print("Shallow Copy:")
    print(shallow)
    print("Deep Copy:")
    print(deep)

# Function Calls
shallow_copy()
assignment_copy()
copy_and_modify()
deep_vs_shallow()