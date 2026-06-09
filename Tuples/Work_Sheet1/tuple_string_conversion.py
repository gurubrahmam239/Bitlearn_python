
"""
Description: Convert a tuple of characters to a string and then back to a tuple.
Useful for text manipulation and transitioning between data representations.
Input: t = ('P', 'y', 't', 'h', 'o', 'n')
Output: String: "Python"
Tuple: ('P', 'y', 't', 'h', 'o', 'n')
"""
#Create a tuple of characters
t = ('P', 'y', 't', 'h', 'o', 'n')
#Convert tuple to string
text = ''.join(t)
#Convert string back to tuple
new_tuple = tuple(text)
#Print results
print("String:", text)
print("Tuple:", new_tuple)