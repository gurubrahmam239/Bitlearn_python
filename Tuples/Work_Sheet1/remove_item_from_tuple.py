
"""
Description: Remove a specific element from a tuple by converting it to a list and back.
Removing elements from tuples is a common interview question testing immutability handling.
Input: t = (1, 2, 3, 4), Remove: 2
Output: (1, 3, 4)
"""
#Create a tuple
t = (1, 2, 3, 4)
#Convert tuple to list
temp = list(t)
#Remove the element
temp.remove(2)
#Convert back to tuple
t = tuple(temp)
#Print updated tuple
print(t)