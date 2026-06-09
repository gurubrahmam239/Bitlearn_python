
"""
5. Remove Dictionary Items
Sometimes, you need to clean up or adjust your dictionary as data changes.
Remove key 'math' from marks = {'math': 80, 'science': 85} using del.
Use .pop() to remove 'name' from info = {'name': 'Amit', 'city': 'Pune'} and print the value removed.
Remove all items from the dictionary: d = {'x': 1, 'y': 2}.
Write a program to remove key 'z' from d = {'x': 1, 'y': 2} only if it exists.
Expected Output: If not found, print 'Key not found'.
"""
#Remove Dictionary Items Using Functions
#1.Remove 'math' using del
def remove_math():
    marks = {'math': 80, 'science': 85}
    del marks['math']
    print("After Removing math:")
    print(marks)
#2. Remove 'name' using pop()
def remove_name():
    info = {'name': 'Amit', 'city': 'Pune'}
    removed = info.pop('name')
    print("\nRemoved Value:", removed)
    print(info)
#3. Remove all items
def clear_dictionary():
    d = {'x': 1, 'y': 2}

    d.clear()

    print("\nAfter Clear:")
    print(d)
#4. Remove key only if it exists
def remove_key():
    d = {'x': 1, 'y': 2}

    if 'z' in d:
        del d['z']
    else:
        print("\nKey not found")
#Function Calls
remove_math()
remove_name()
clear_dictionary()
remove_key()