
"""
Description: Convert a list to a tuple and a tuple to a list using built-in functions.
Mastering conversion between these types is vital for interoperability in Python programs.
Input: lst = [1, 2, 3], tup = (4, 5, 6)
Output: Tuple: (1, 2, 3)
List: [4, 5, 6]
"""
#Create a list and a tuple
lst = [1, 2, 3]
tup = (4, 5, 6)
#Convert list to tuple
new_tuple = tuple(lst)
#Convert tuple to list
new_list = list(tup)
#Print results
print("Tuple:", new_tuple)
print("List:", new_list)