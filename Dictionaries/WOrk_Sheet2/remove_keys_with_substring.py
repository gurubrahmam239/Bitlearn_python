
"""
22. Remove Keys with Substring
Remove all keys from the dictionary that contain a certain substring (like a keyword filter).
Input: d = {'sun': 1, 'sunny': 2, 'rain': 3}, substring = 'sun'
Expected Output: {'rain': 3}
"""
#Remove keys containing a substring
def remove_keys():
    d = {'sun': 1,'sunny': 2,'rain': 3}
    substring = 'sun'
    result = {}
    for key in d:
        if substring not in key:
            result[key] = d[key]
    print(result)
remove_keys()