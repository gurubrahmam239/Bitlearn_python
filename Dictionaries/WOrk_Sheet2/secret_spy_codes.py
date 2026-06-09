
"""
6. Secret Spy Codes
You intercepted a list of coded messages (keys), but your team uses new code names (a mapping). How will you quickly rename every code to its new secret label?
Input: codes = {'alpha': 'ok', 'beta': 'wait'}, new_labels = {'alpha': 'red', 'beta': 'blue'}
Expected Output: {'red': 'ok', 'blue': 'wait'}
"""
#Rename dictionary keys using a mapping
def rename_codes():
    codes = {'alpha': 'ok','beta': 'wait'}
    new_labels = {'alpha': 'red','beta': 'blue'}
    result = {}
    for key in codes:
        result[new_labels[key]] = codes[key]
    print(result)
rename_codes()