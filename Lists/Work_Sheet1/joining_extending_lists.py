
"""
Joining and Extending Lists
Log Session two lists: list1 = ["a", "b", "c"] and list2 = [1, 2, 3].
Concatenate the two lists into a new list.
Use the extend() method to add list2 to list1.
Print the final lists.
"""
#Create two lists
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
#Concatenate the lists
new_list = list1 + list2
#Extend list1 with list2
list1.extend(list2)
#Print the lists
print("Concatenated List:", new_list)
print("Extended List1:", list1)
print("List2:", list2)