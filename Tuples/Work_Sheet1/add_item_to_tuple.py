
"""
Description: Add an item to a tuple by converting it to a list and back to a tuple.
This demonstrates tuple immutability and how to work around it for adding elements.
Input: t = (1, 2, 3), Add: 4
Output: (1, 2, 3, 4)
"""
#Create a tuple
t = (1, 2, 3)
#Convert tuple to list
temp = list(t)
#Add new item
temp.append(4)
#Convert back to tuple
t = tuple(temp)
#Print updated tuple
print(t)