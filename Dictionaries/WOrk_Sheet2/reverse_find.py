
"""
14. Value to Key Reverse Find
You know a value, but not which key owns it. Trace back and report the key for a given value!
Input: d = {'x': 100, 'y': 200}, value = 200
Expected Output: Key for value 200: 'y'
"""
#Find key from a given value
def find_key():
    d = {'x': 100,'y': 200}
    value = 200
    for key in d:
        if d[key] == value:
            print("Key for value 200:", key)
find_key()