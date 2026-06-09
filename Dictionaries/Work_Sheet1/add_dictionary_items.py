
"""
4. Add Dictionary Items
Dynamic addition of new items allows for scalable and flexible data storage.
Add 'Bangalore': 12000000 to cities = {'Delhi': 18000000, 'Mumbai': 20000000}.
Add a key 'status' with value 'active' to user = {'name': 'Riya'} only if it doesn’t exist.
Given a list ['dog', 'cat', 'rabbit'], create a dictionary with words as keys and their lengths as values.
Expected Output: {'dog': 3, 'cat': 3, 'rabbit': 6}
Merge two dictionaries: d1 = {'x': 1} and d2 = {'y': 2}.
Expected Output: {'x': 1, 'y': 2}
"""
#Add Dictionary Items Using Functions
#1. Add Bangalore population
def add_city():
    cities = {
        'Delhi': 18000000,
        'Mumbai': 20000000
    }
    cities['Bangalore'] = 12000000
    print("Cities:")
    print(cities)
#2. Add status only if it doesn't exist
def add_status():
    user = {'name': 'Riya'}
    if 'status' not in user:
        user['status'] = 'active'
    print("\nUser:")
    print(user)
#3. Create dictionary with word lengths
def word_lengths():
    words = ['dog', 'cat', 'rabbit']
    result = {}
    for word in words:
        result[word] = len(word)
    print("\nWord Lengths:")
    print(result)
#4. Merge two dictionaries
def merge_dicts():
    d1 = {'x': 1}
    d2 = {'y': 2}
    d1.update(d2)
    print("\nMerged Dictionary:")
    print(d1)
#Function Calls
add_city()
add_status()
word_lengths()
merge_dicts()